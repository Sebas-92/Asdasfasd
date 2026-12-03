"""Prepara la cara para la burbuja: quita los saltos de encuadre del avatar de HeyGen.

El avatar alterna plano cercano y plano medio cada 3-6 s, y en un círculo pequeño eso
se ve como un corte. Este script detecta cada salto, mide la cara en cada tramo y
recorta un cuadrado donde la cara tiene siempre el mismo tamaño y posición. En cada
salto hace un fundido corto para que no se note.

Uso: python3 video-guia/estabilizar.py assets/avatar.mp4 assets/cara.mp4 [lado=1000]
"""
import subprocess, sys
import numpy as np
import cv2

entrada, salida = sys.argv[1], sys.argv[2]
LADO = int(sys.argv[3]) if len(sys.argv) > 3 else 1000
K = 2.15        # lado del recorte = K × ancho de la cara (más alto = cara más lejos)
ALTO_CARA = .44  # centro de la cara a esta fracción del alto del recorte
FUNDIDO = 5      # cuadros de fundido en cada salto

cap = cv2.VideoCapture(entrada)
cuadros = []
while True:
    ok, f = cap.read()
    if not ok:
        break
    cuadros.append(f)
H, W = cuadros[0].shape[:2]
print(f"{len(cuadros)} cuadros {W}x{H}")

# 1. Saltos: diferencia brusca entre cuadros seguidos
peq = [cv2.cvtColor(cv2.resize(f, (108, 192)), cv2.COLOR_BGR2GRAY).astype(np.float32) for f in cuadros]
dif = np.array([0] + [np.abs(peq[i] - peq[i - 1]).mean() for i in range(1, len(peq))])
umbral = max(8.0, np.median(dif) * 6)
saltos = [i for i in range(1, len(dif)) if dif[i] > umbral]
saltos = [s for j, s in enumerate(saltos) if j == 0 or s - saltos[j - 1] > 10]
print("saltos (s):", [round(s / 30, 2) for s in saltos])

# 2. Cara en cada cuadro y mediana por tramo
cc = cv2.CascadeClassifier(cv2.data.haarcascades + "haarcascade_frontalface_default.xml")
det = []
for f in cuadros:
    g = cv2.cvtColor(cv2.resize(f, (W // 2, H // 2)), cv2.COLOR_BGR2GRAY)
    r = cc.detectMultiScale(g, 1.1, 5, minSize=(80, 80))
    det.append(None if not len(r) else max(r, key=lambda b: b[2]) * 2)
limites = [0] + saltos + [len(cuadros)]
cajas = []
for a, b in zip(limites, limites[1:]):
    v = np.array([[x + w / 2, y + h / 2, w] for d in det[a:b] if d is not None for x, y, w, h in [d]])
    cx, cy, w = np.median(v, axis=0) if len(v) else (W / 2, H * .28, W * .4)
    lado = min(K * w, W, H)
    x0 = int(np.clip(cx - lado / 2, 0, W - lado)); y0 = int(np.clip(cy - ALTO_CARA * lado, 0, H - lado))
    cajas += [(x0, y0, int(lado))] * (b - a)
    print(f"tramo {a/30:5.2f}-{b/30:5.2f}s cara {w:.0f}px → recorte {int(lado)} en ({x0},{y0})")

# 3. Recorte normalizado + fundido en los saltos
ff = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "bgr24",
                       "-s", f"{LADO}x{LADO}", "-r", "30", "-i", "-", "-i", entrada, "-map", "0:v", "-map", "1:a",
                       "-c:v", "libx264", "-crf", "15", "-preset", "medium", "-pix_fmt", "yuv420p",
                       "-c:a", "copy", "-shortest", salida], stdin=subprocess.PIPE)
norm = lambda i: cv2.resize(cuadros[i][cajas[i][1]:cajas[i][1] + cajas[i][2], cajas[i][0]:cajas[i][0] + cajas[i][2]],
                            (LADO, LADO), interpolation=cv2.INTER_AREA)
previo = None
for i in range(len(cuadros)):
    img = norm(i)
    s = max([s for s in saltos if s <= i], default=None)
    if s is not None and i - s < FUNDIDO:
        if i == s:
            previo = norm(s - 1)
        a = (i - s + 1) / (FUNDIDO + 1)
        img = cv2.addWeighted(previo, 1 - a, img, a, 0)
    ff.stdin.write(img.tobytes())
ff.stdin.close(); ff.wait()
print("Listo:", salida)
