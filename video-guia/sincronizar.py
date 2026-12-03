"""Genera cues.js a partir del SRT de HeyGen: tiempos de cada escena y subtítulos.

Uso: python3 video-guia/sincronizar.py video-guia/assets/avatar.srt <duracion_avatar_s>
Cada frase clave del guion se ubica en el SRT; la hora de una palabra dentro de un
bloque se estima en proporción a su posición en el texto.
"""
import json, re, sys, unicodedata

srt, dur = sys.argv[1], float(sys.argv[2])

def seg_t(s):
    h, m, rest = s.split(':'); sec, ms = rest.replace('.', ',').split(',')
    return int(h) * 3600 + int(m) * 60 + int(sec) + int(ms) / 1000

bloques = []
for b in re.split(r'\n\s*\n', open(srt, encoding='utf-8').read().strip()):
    ls = [l for l in b.strip().splitlines() if l.strip()]
    i = next(k for k, l in enumerate(ls) if '-->' in l)
    a, z = [seg_t(x.strip()) for x in ls[i].split('-->')]
    bloques.append({'a': a, 'b': z, 'txt': ' '.join(ls[i + 1:]).strip()})

norm = lambda s: unicodedata.normalize('NFD', s.lower()).encode('ascii', 'ignore').decode()

# Texto continuo con el tiempo estimado de cada carácter
chars, tiempos = '', []
for bl in bloques:
    t = norm(bl['txt']) + ' '
    for k in range(len(t)):
        tiempos.append(bl['a'] + (bl['b'] - bl['a']) * k / max(1, len(t) - 1))
    chars += t

def cuando(frase, desde=0):
    i = chars.find(norm(frase), desde)
    if i < 0:
        raise SystemExit(f'No encontré «{frase}» en el SRT')
    return round(tiempos[i], 2), i

pos = 0
def sig(frase):
    global pos
    t, pos = cuando(frase, pos)
    return t

c = {}
c['s1b'] = [0.0, sig('tu sueno'), sig('lo que comes'), sig('tu estres')]
c['s2'] = sig('muchas veces')
c['s2b'] = sig('pero la salud')
c['s3'] = sig('por eso prepare')
c['s4'] = sig('trae un test')
c['s4b'] = [c['s4'], sig('mapas'), sig('un plan')]
c['s5'] = sig('es gratis')
c['s6'] = sig('y cada semana')
sig('nos leemos'); c['s7'] = round(bloques[-1]['b'] - 0.15, 2)
c['fin'] = round(dur + 2.0, 2)
c['subs'] = [{'a': b['a'], 'b': b['b'], 'txt': b['txt'].replace('sebamad punto ce ele', 'sebamad.cl')} for b in bloques]

open(__file__.replace('sincronizar.py', 'cues.js'), 'w', encoding='utf-8').write('window.CUES = ' + json.dumps(c, ensure_ascii=False, indent=1) + ';\n')
print(json.dumps({k: v for k, v in c.items() if k != 'subs'}, ensure_ascii=False))
