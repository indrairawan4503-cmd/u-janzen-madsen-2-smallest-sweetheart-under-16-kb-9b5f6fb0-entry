import json,re,glob,os,sys
M={'happy':'yay','sad':'sorry','tired':'rest','anxious':'breathe','angry':'vent','excited':'thrilling','lonely':'company','bored':'game'}
W=lambda s:re.findall(r'[^\W_]+',s)
N=lambda s:[w for w in W(s)if w!='I'and w[0].isupper()]
I=sys.argv[1]if len(sys.argv)>1 else os.environ.get('MAKEFUN_INPUT_DIR','/input')
O=sys.argv[2]if len(sys.argv)>2 else os.environ.get('MAKEFUN_OUTPUT_DIR','/output')
os.makedirs(O,exist_ok=True)
for p in glob.glob(I+'/*.in'):
 c=json.load(open(p,encoding='utf-8'));g=c['message'];m={w.lower()for w in W(g)if len(w)>2}
 u=[h[6:]for h in c['history']if h[:6]=='user: ']
 r=[]
 for l in u:
  if any(w.lower()in m for w in W(l)if len(w)>2):
   for n in N(l):
    if n not in r:r.append(n)
 s=c['name']+', '+M[c['mood']]+'!'
 if r:s+=' I remember '+' and '.join(r)+'.'
 q=[h[11:]for h in c['history']if h[:11]=='companion: ']
 if q and[w.lower()for w in W(s)]==[w.lower()for w in W(q[-1])]:s+=' again'
 d=[]
 for n in N(g):
  if n not in d:d.append(n)
 e=[];t=''
 for n in d:
  x=(t+' '+n).strip()
  if len(x)>90:e+=[t];t=n
  else:t=x
 if t:e+=[t]
 open(O+'/'+os.path.basename(p)[:-3]+'.out','w',encoding='utf-8').write(json.dumps({'reply':s,'remember':e})+'\n')
