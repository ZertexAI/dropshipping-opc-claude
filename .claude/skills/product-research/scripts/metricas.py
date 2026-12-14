"""Métricas por cuenta para Product Research OPC (las usa refrescar.py).
Uso: python3 metricas.py perfiles.json salida.json  — fechas sacadas del código del reel (igfecha)."""
import json,sys,re,time,statistics,os
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from igfecha import ts
def vistas(t):
    t=(t or '').strip()
    m=re.match(r'([\d.,]+)\s*(M|mil|K|k)?',t)
    if not m: return None
    n,u=m.group(1),m.group(2)
    if u: v=float(n.replace('.','').replace(',','.')) if ',' in n else float(n)
    else: v=float(n.replace('.','').replace(',',''))
    return int(v*{'M':1e6,'mil':1e3,'K':1e3,'k':1e3}.get(u,1))
def seg(s):
    s=(s or '').replace('.','').replace(',','')
    return int(s) if s.isdigit() else None
P=json.load(open(sys.argv[1])); now=time.time(); D=86400
out={}
for acc,v in P.items():
    rs=[]
    for r in v['reels']:
        c,t=r[0],r[1]; img=r[3] if len(r)>3 else ''
        try: f=ts(c)
        except Exception: continue
        rs.append(dict(c=c,v=vistas(t),f=f,pin=bool(r[2]) if len(r)>2 else False,img=img))
    rs=[r for r in rs if r['v'] is not None]
    head=v.get('head','')
    m=re.search(r'([\d.,]+)\s*publicaciones',head); posts=seg(m.group(1)) if m else None
    fol=seg(v.get('fol_title')) 
    if fol is None:
        m=re.search(r'([\d.,]+\s*(?:mil|M)?)\s*seguidores',head); fol=vistas(m.group(1)) if m else None
    if not rs:
        out[acc]=dict(u=acc,seguidores=fol,posts=posts,reels=0,head=head,links=v.get('links',[])); continue
    fs=sorted(r['f'] for r in rs)
    vs=[r['v'] for r in rs]; med=statistics.median(vs)
    d30=[r for r in rs if now-r['f']<=30*D]; d60=[r for r in rs if now-r['f']<=60*D]; d10=[r for r in rs if now-r['f']<=10*D]
    cron=sorted(rs,key=lambda r:r['f'])
    primer=next((i+1 for i,r in enumerate(cron) if r['v']>=100000),None)
    dias_primer=round((cron[primer-1]['f']-cron[0]['f'])/D,1) if primer else None
    span=max(1,(now-fs[0])/D)
    ritmo=len(d30)/min(30,span)*7 if d30 else 0
    top=sorted(rs,key=lambda r:-r['v'])[:6]
    out[acc]=dict(u=acc,seguidores=fol,posts=posts,reels=len(rs),
        desde=time.strftime('%Y-%m-%d',time.localtime(fs[0])),ultimo=time.strftime('%Y-%m-%d',time.localtime(fs[-1])),
        dias_ult=round((now-fs[-1])/D,1),activa=(now-fs[-1])<=14*D,
        ritmo_sem=round(ritmo,1),r30=len(d30),r10=len(d10),
        vmed=int(med),vmax=max(vs),v30=sum(r['v'] for r in d30),v10max=max([r['v'] for r in d10],default=0),
        p100k=round(100*sum(1 for x in vs if x>=100000)/len(vs)),p1m=round(100*sum(1 for x in vs if x>=1000000)/len(vs)),
        pout=round(100*sum(1 for x in vs if x>=2*med and x>=10000)/len(vs)),
        n100k=sum(1 for x in vs if x>=100000),n1m=sum(1 for x in vs if x>=1000000),
        primer_viral=primer,dias_primer_viral=dias_primer,
        top=[dict(c=r['c'],v=r['v'],f=time.strftime('%Y-%m-%d',time.localtime(r['f'])),img=r['img']) for r in top],
        head=head,links=v.get('links',[]))
json.dump(out,open(sys.argv[2],'w'),ensure_ascii=False,indent=1)
print(len(out),'cuentas')
