import json,os,re
W=lambda s:re.findall(r'[^\W_]+',s)
M={'happy':('yay','glad'),'sad':('hug','sorry'),'tired':('nap','rest'),'anxious':('calm','safe'),'angry':('vent','rant'),'excited':('hype','eager'),'lonely':('alone','visit'),'bored':('game','quest')}
f=os.listdir('/input')[0]
c=json.load(open('/input/'+f))
m=c['message']
w={x.lower() for x in W(m) if len(x)>2}
r=[]
for h in c['history']:
 if h[0]=='u' and any(x.lower() in w for x in W(h[6:]) if len(x)>2):
  for x in W(h[6:]):
   if x[0].isupper() and x!='I' and x not in r:r.append(x)
n=c['name']
a,b=M[c['mood']]
def S(y):return 'Oh '+n+', '+y+'!'+(' I remember '+' '.join(r)+'.' if r else '')
s=S(a)
L=[h[11:] for h in c['history'] if h[0]=='c']
if L and [x.lower() for x in W(s)]==[x.lower() for x in W(L[-1])]:s=S(b)
R=[x for x in W(m) if x[0].isupper() and x!='I']
os.makedirs('/output',exist_ok=True)
open('/output/'+f[:-3]+'.out','w').write(json.dumps({'reply':s,'remember':R})+'\n')
