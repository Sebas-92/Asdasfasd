"""Recorta a Sebastián (cara y hombros, sin fondo) del avatar de HeyGen.

1. Quita el fondo con Robust Video Matting (modelo ONNX en assets/modelos/).
2. Iguala el encuadre entre los saltos de plano de HeyGen (cercano/medio), igual que estabilizar.py,
   y hace un fundido corto en cada salto.
3. Guarda dos videos del mismo tamaño: el color (<base>.mp4, con el audio) y la transparencia
   (<base>-alfa.mp4, en grises). render-circulo.mjs los une con alphamerge.

Uso: python3 video-guia/recortar.py assets/avatar.mp4 assets/cuerpo
Modelo: https://github.com/PeterL1n/RobustVideoMatting/releases/download/v1.0.0/rvm_mobilenetv3_fp32.onnx
"""
import os, subprocess, sys
import numpy as np
import cv2
import onnxruntime as ort

entrada, base = sys.argv[1], sys.argv[2]
OW, OH = 900, 1080      # tamaño del recorte de salida
K = 2.2                 # ancho del recorte = K × ancho de la cara (más alto = figura más pequeña)
ALTO_CARA = .30         # centro de la cara a esta fracción del alto del recorte
FUNDIDO = 5             # cuadros de fundido en cada salto (si DISIMULAR es False)
DISIMULAR = True        # en cada salto la figura baja y se desvanece, y vuelve a subir: el cambio de cámara no se ve
SALE, ENTRA = .22, .34  # segundos de salida antes del salto y de entrada después
DESVANECER = .07        # el borde inferior se desvanece en esta fracción del alto
modelo = os.path.join(os.path.dirname(os.path.abspath(__file__)), "assets/modelos/rvm_mobilenetv3_fp32.onnx")


def cuadros():
    cap = cv2.VideoCapture(entrada)
    while True:
        ok, f = cap.read()
        if not ok:
            return
        yield f


# Pasada 1: saltos de plano y posición de la cara (sin guardar los cuadros completos)
cc = cv2.CascadeClassifier(cv2.data.haarcascades + "haarcascade_frontalface_default.xml")
peq, det = [], []
for f in cuadros():
    H, W = f.shape[:2]
    peq.append(cv2.cvtColor(cv2.resize(f, (108, 192)), cv2.COLOR_BGR2GRAY).astype(np.float32))
    r = cc.detectMultiScale(cv2.cvtColor(cv2.resize(f, (W // 2, H // 2)), cv2.COLOR_BGR2GRAY), 1.1, 5, minSize=(80, 80))
    det.append(None if not len(r) else max(r, key=lambda q: q[2]) * 2)
N = len(peq)
dif = np.array([0] + [np.abs(peq[i] - peq[i - 1]).mean() for i in range(1, N)])
umbral = max(8.0, np.median(dif) * 6)
saltos = [i for i in range(1, N) if dif[i] > umbral]
saltos = [s for j, s in enumerate(saltos) if j == 0 or s - saltos[j - 1] > 10]
print("saltos (s):", [round(s / 30, 2) for s in saltos])
# La composición lee los saltos para que el halo acompañe la salida y entrada de la figura
with open(base + "-saltos.js", "w") as fj:
    fj.write("window.SALTOS = %s;\n" % [round(s / 30, 3) for s in saltos])

limites = [0] + saltos + [N]
cajas = []
for a, b in zip(limites, limites[1:]):
    v = [[x + w / 2, y + h / 2, w] for d in det[a:b] if d is not None for x, y, w, h in [d]]
    cx, cy, w = np.median(np.array(v), axis=0) if v else (W / 2, H * .28, W * .4)
    ancho = min(K * w, W); alto = ancho * OH / OW
    x0 = int(np.clip(cx - ancho / 2, 0, W - ancho)); y0 = int(np.clip(cy - ALTO_CARA * alto, 0, H - alto))
    cajas += [(x0, y0, int(ancho), int(alto))] * (b - a)
    print(f"tramo {a/30:5.2f}-{b/30:5.2f}s cara {w:.0f}px → {int(ancho)}x{int(alto)} en ({x0},{y0})")

# Bordes suaves: abajo y a los lados (los hombros tocan los bordes del recorte)
abajo = np.ones((OH, 1), np.float32)
n = int(OH * DESVANECER); abajo[-n:, 0] = np.linspace(1, 0, n) ** 1.5
lados = np.ones((1, OW), np.float32)
m = int(OW * .09); lados[0, :m] = np.linspace(0, 1, m) ** 1.5; lados[0, -m:] = lados[0, :m][::-1]
degradado = abajo * lados


def ffmpeg(ruta, fmt, audio):
    cmd = ["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", fmt, "-s", f"{OW}x{OH}", "-r", "30", "-i", "-"]
    cmd += ["-i", entrada, "-map", "0:v", "-map", "1:a", "-c:a", "copy", "-shortest"] if audio else []
    return subprocess.Popen(cmd + ["-c:v", "libx264", "-crf", "14", "-preset", "medium", "-pix_fmt", "yuv420p" if audio else "yuv444p", ruta], stdin=subprocess.PIPE)


# Pasada 2: fondo fuera con RVM (estado recurrente reiniciado en cada salto), recorte y fundidos
ses = ort.InferenceSession(modelo, providers=["CPUExecutionProvider"])
dr = np.array([0.25], np.float32)
fc, fa = ffmpeg(base + ".mp4", "bgr24", True), ffmpeg(base + "-alfa.mp4", "gray", False)
rec, previo, ultimo = None, None, None
for i, f in enumerate(cuadros()):
    if i == 0 or i in saltos:
        rec = [np.zeros([1, 1, 1, 1], np.float32)] * 4
    src = cv2.cvtColor(f, cv2.COLOR_BGR2RGB).astype(np.float32).transpose(2, 0, 1)[None] / 255
    for _ in range(3 if (i == 0 or i in saltos) else 1):  # unas pasadas extra para asentar el estado
        fgr, pha, *rec = ses.run(None, {"src": src, "r1i": rec[0], "r2i": rec[1], "r3i": rec[2], "r4i": rec[3], "downsample_ratio": dr})
    x, y, w, h = cajas[i]
    color = cv2.cvtColor((fgr[0].transpose(1, 2, 0) * 255).clip(0, 255).astype(np.uint8), cv2.COLOR_RGB2BGR)
    c = cv2.resize(color[y:y + h, x:x + w], (OW, OH), interpolation=cv2.INTER_AREA).astype(np.float32)
    a = cv2.resize(pha[0, 0][y:y + h, x:x + w], (OW, OH), interpolation=cv2.INTER_AREA) * 255 * degradado
    if i in saltos:
        previo = ultimo
    s = max([s for s in saltos if s <= i], default=None)
    if DISIMULAR:
        k = 0.0
        for sj in saltos:
            dt = (i - sj) / 30
            if -SALE <= dt < 0:
                q = (dt + SALE) / SALE; k = max(k, q * q)                 # sale acelerando
            elif 0 <= dt < ENTRA:
                q = 1 - dt / ENTRA; k = max(k, q ** 3)                     # entra frenando
        if k > 0:
            dy = int(k * .32 * OH)
            M = np.float32([[1, 0, 0], [0, 1, dy]])
            c = cv2.warpAffine(c, M, (OW, OH)); a = cv2.warpAffine(a, M, (OW, OH)) * (1 - k)
            if k > .05:
                r = int(1 + k * 12) * 2 + 1
                c = cv2.GaussianBlur(c, (r, r), 0); a = cv2.GaussianBlur(a, (r, r), 0)
    elif s is not None and i - s < FUNDIDO:
        p = (i - s + 1) / (FUNDIDO + 1)
        c, a = previo[0] * (1 - p) + c * p, previo[1] * (1 - p) + a * p
    else:
        ultimo = (c, a)
    fc.stdin.write(c.clip(0, 255).astype(np.uint8).tobytes()); fa.stdin.write(a.clip(0, 255).astype(np.uint8).tobytes())
    if i % 100 == 0:
        print(f"{i}/{N}", flush=True)
for p in (fc, fa):
    p.stdin.close(); p.wait()
print("Listo:", base + ".mp4", base + "-alfa.mp4")
