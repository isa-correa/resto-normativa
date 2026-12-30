"""Convierte un lote escrito en texto corto a tools/respuestas/lote-zNN.json.
Uso: python3 tools/resto/lote_txt.py tools/resto/didactico/zNN.txt
Formato por pregunta:
@id letra_correcta
a: explicación de la opción a
b: ...
! Truco (opcional)
§ Precepto nuevo (opcional)
"""
import json, glob, sys, re, os
src = sys.argv[1]
R = {}
for f in sorted(glob.glob('tools/respuestas/*.json')):
    if os.path.basename(f) >= 'lote-z': continue
    R.update(json.load(open(f)))
D = {p['id']: p for p in json.load(open('tools/preguntas.json'))['preguntas']}
out = {}; cur = None
for line in open(src, encoding='utf-8'):
    line = line.rstrip('\n')
    if not line.strip(): continue
    m = re.match(r'@(\S+) ([a-e])$', line)
    if m:
        k, c = m.group(1), 'abcde'.index(m.group(2))
        assert k in D, 'id desconocido ' + k
        base = R[k]
        if base['correcta'] != c: print('AVISO: cambia la correcta en', k, base['correcta'], '->', c)
        cur = out[k] = {'bloque': base['bloque'], 'precepto': base['precepto'], 'correcta': c, 'justificaciones': [None]*len(D[k]['opciones'])}
        continue
    if line.startswith('! '): cur['ojo'] = line[2:]; continue
    if line.startswith('§ '): cur['precepto'] = line[2:]; continue
    m = re.match(r'([a-e]): (.*)$', line)
    assert m and cur, 'línea rara: ' + line
    cur['justificaciones']['abcde'.index(m.group(1))] = m.group(2)
for k, v in out.items():
    assert all(v['justificaciones']), 'faltan opciones en ' + k
    assert all('—' not in j and '–' not in j for j in v['justificaciones']), 'raya en ' + k
n = re.search(r'(z\d+)', src).group(1)
json.dump(out, open(f'tools/respuestas/lote-{n}.json', 'w'), ensure_ascii=False, indent=1)
print(n, len(out), 'preguntas')
