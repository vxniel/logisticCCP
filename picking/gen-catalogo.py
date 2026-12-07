# Genera picking/catalogo.json (código -> descripción, código de barras -> código) desde la app. Ejecutar tras actualizar los datos.
import json,sys
s=open('../fuente/index.src.html',encoding='utf8').read(); d=json.JSONDecoder()
arr,_=d.raw_decode(s[s.index('[',s.index('const DATA=')):])
ref,_=d.raw_decode(s[s.index('REF_DESC_CATALOGO = ')+len('REF_DESC_CATALOGO = '):])
D={};B={}
for k,v in ref.items(): D[k]=v
for a in arr:
    D[a['cod']]=a['desc']
    for b in a.get('barras',[]): B[b]=a['cod']
json.dump({'d':D,'b':B},open('catalogo.json','w',encoding='utf8'),ensure_ascii=False,separators=(',',':'))
print(len(D),len(B))
