import json,glob,sys
b=sys.argv[1]; a=int(sys.argv[2]); z=int(sys.argv[3])
D={p['id']:p for p in json.load(open('tools/preguntas.json'))['preguntas']}
R={}
for f in sorted(glob.glob('tools/respuestas/*.json')): R.update(json.load(open(f)))
ids=[k for k,v in R.items() if v.get('bloque')==b and k in D]
ids.sort()
print(len(ids),'en el bloque')
for k in ids[a:z]:
    p=D[k];v=R[k]
    print('##',k,'|',v['precepto'])
    print(p['enunciado'][:260])
    for i,o in enumerate(p['opciones']): print(' ','*' if i==v.get('correcta') else ' ',chr(97+i)+')',o[:150])
