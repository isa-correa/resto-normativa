"""python3 tools/resto/ojo_patch.py fichero.txt  (líneas 'id | truco') actualiza 'ojo' en lote-z*.json"""
import json,glob,sys
new={}
for l in open(sys.argv[1],encoding='utf-8'):
    l=l.strip()
    if l:
        k,t=l.split(' | ',1); assert '—' not in t and '–' not in t,k; new[k.strip()]=t.strip()
n=0
for f in glob.glob('tools/respuestas/lote-z*.json'):
    d=json.load(open(f));ch=False
    for k in d:
        if k in new: d[k]['ojo']=new[k]; ch=True; n+=1
    if ch: json.dump(d,open(f,'w'),ensure_ascii=False,indent=1)
print('actualizados',n,'de',len(new))
