import json,glob,sys
P={p['id']:p for p in json.load(open('tools/preguntas.json'))['preguntas']}
R={}
for f in sorted(glob.glob('tools/respuestas/lote-z*.json')): R.update(json.load(open(f)))
ids=list(R)
a,z=int(sys.argv[1]),int(sys.argv[2])
for k in ids[a:z]:
    p=P[k];r=R[k]
    print(k,'|',p['enunciado'][:110].replace('\n',' '),'=>',p['opciones'][r['correcta']][:70],'| O:',(r.get('ojo') or '')[:110])
