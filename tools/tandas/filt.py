import json,re,glob,sys
known=set(open('known.txt').read().split())
rows=[]
for f in glob.glob('l[0-9].json'): rows+=json.load(open(f))
CHAIN=re.compile(r'norauto|midas|feu vert|euromaster|leroy|ikea|bosch car|first stop|speedy|confort auto|aki |bricomart|carglass|rodi|vulco|point s|endesa|iberdrola|repsol|securitas|grupo|s\.l\.?$|sl$',re.I)
seen=set();out=[]
for r in rows:
    if r['web'] or not r['name']: continue
    t=r['text'].replace(' ',' ')
    m=re.search(r'(?:\+34\s?)?([67]\d{2})\s?(\d{2})\s?(\d{2})\s?(\d{2})\b',t) or re.search(r'(?:\+34\s?)?([67]\d{2})\s?(\d{3})\s?(\d{3})\b',t)
    if not m: continue
    ph=''.join(m.groups())
    if len(ph)!=9 or ph in known or ph in seen: continue
    mid=re.search(r'16s%2Fg%2F(1\d[a-z0-9])',r['href']); mid=mid.group(1) if mid else ''
    if not re.match(r'11[v-z]|12',mid): continue
    if CHAIN.search(r['name']): continue
    rv=re.search(r'\((\d[\d.]*)\)',t); rv=int(rv.group(1).replace('.','')) if rv else 0
    seen.add(ph); out.append(dict(n=r['name'],q=r['q'],mid=mid,ph=ph,rv=rv,rating=r['rating'],href=r['href']))
json.dump(out,open('cand.json','w'),ensure_ascii=False)
from collections import Counter
print(len(rows),len(out)); print(Counter(o['q'].split(' en ')[0] for o in out)); print(Counter(o['q'].split(' en ')[1] for o in out))
