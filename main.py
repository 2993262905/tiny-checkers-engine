import json,os,sys,urllib.request,random
U=os.environ.get("MAKEFUN_ENV_URL") or sys.exit("no env")
F="abcdefgh"
def N(i):
 r=i//4;return F[(i%4)*2+r%2]+str(r+1)
S=[];J=[]
for i in range(32):
 r=i//4;f=(i%4)*2+r%2;S.append([]);J.append([])
 for d,(a,b) in enumerate(((-1,-1),(-1,1),(1,-1),(1,1))):
  if 0<=r+a<8 and 0<=f+b<8:S[-1].append(((r+a)*4+(f+b)//2,d))
  if 0<=r+2*a<8 and 0<=f+2*b<8:J[-1].append(((r+2*a)*4+(f+2*b)//2,(r+a)*4+(f+b)//2,d))
D={1:(2,3),-1:(0,1),2:(0,1,2,3),-2:(0,1,2,3)}
PM=list(map(int,"00001111222233334455666677880000"))
PK=list(map(int,"01101221123202200220232112210110"))
M=100000
random.seed(1);Z=[random.getrandbits(64) for _ in range(160)]
G=[0,0,0]
def v(p,i):
 return (100+PM[i] if p==1 else 120+PK[i] if p==2 else -(100+PM[31-i]) if p==-1 else -(120+PK[31-i]))
def I(b):
 s=0;h=0;t=0
 for i,p in enumerate(b):
  if p:s+=v(p,i);h^=Z[i*5+p+2];t+=1
 G[:]=s,h,t
def V(b,i,p,c,t,q,o):
 d=D[p]
 for e,m,k in J[i]:
  if k not in d:continue
  x=b[m]
  if x and x*c<0 and b[e]==0:
   b[e]=p;b[i]=0;b[m]=0
   if abs(p)==1 and ((c==1 and e>=28) or (c==-1 and e<4)):o.append((tuple(t+[e]),tuple(q+[m])))
   else:
    n=len(o);V(b,e,p,c,t+[e],q+[m],o)
    if len(o)==n:o.append((tuple(t+[e]),tuple(q+[m])))
   b[m]=x;b[i]=p;b[e]=0
def C(b,c):
 o=[]
 for i,p in enumerate(b):
  if p*c>0:V(b,i,p,c,[i],[],o)
 return o
def A(b,c):
 o=[];u=[]
 for i,p in enumerate(b):
  if p*c>0:
   V(b,i,p,c,[i],[],o)
   for e,k in S[i]:
    if k in D[p] and b[e]==0:u.append(((i,e),()))
 return o if o else u
def H(b,c):
 return any(b[e]==0 for i,p in enumerate(b) if p*c>0 for e,k in S[i] if k in D[p])
def P(b,m):
 t,q=m;p=b[t[0]];ds=-v(p,t[0]);dz=Z[t[0]*5+p+2];z=[]
 for s in q:
  x=b[s];z.append(x);ds-=v(x,s);dz^=Z[s*5+x+2];b[s]=0
 b[t[0]]=0;f=False;np=p
 if abs(p)==1 and ((p==1 and t[-1]>=28) or (p==-1 and t[-1]<4)):np=p*2;f=True
 ds+=v(np,t[-1]);dz^=Z[t[-1]*5+np+2];b[t[-1]]=np
 G[0]+=ds;G[1]^=dz;G[2]-=len(q)
 return (t,q,z,f,ds,dz)
def R(b,u):
 t,q,z,f,ds,dz=u;G[0]-=ds;G[1]^=dz;G[2]+=len(q);p=b[t[-1]]
 if f:p//=2
 b[t[-1]]=0;b[t[0]]=p
 for s,x in zip(q,z):b[s]=x
T={};K={};H2={};Y=[0]
def O(v,b,c,y,t):
 def k(m):
  p,q=m;s=0
  if m==t:s+=1000000
  s+=len(q)*10000
  w=b[p[0]]
  if abs(w)==1 and ((c==1 and p[-1]>=28) or (c==-1 and p[-1]<4)):s+=5000
  if K.get(y)==m:s+=4000
  return -(s+H2.get(m,0))
 return sorted(v,key=k)
def Q(b,c,a,d):
 Y[0]+=1;v=(G[0]+(G[0]//10)*(12-G[2]) if G[2]<=10 else G[0])*c
 if v>=d:return d
 if v>a:a=v
 w=C(b,c)
 if not w:return -M if not H(b,c) else a
 for x in w:
  u=P(b,x);v=-Q(b,-c,-d,-a);R(b,u)
  if v>=d:return d
  if v>a:a=v
 return a
def W(b,c,h,a,d,y):
 Y[0]+=1
 if Y[0]>35000:raise TimeoutError
 if h<=0:return Q(b,c,a,d)
 k=(G[1],c,h);e=T.get(k);t=None
 if e:
  t=e[1]
  if e[0]==0:return e[2]
  if e[0]==1 and e[2]>=d:return e[2]
  if e[0]==2 and e[2]<=a:return e[2]
 m=A(b,c)
 if not m:return -M+y
 m=O(m,b,c,y,t);s=-M;g2=m[0];f=2
 for j,x in enumerate(m):
  u=P(b,x)
  try:
   if j==0:v=-W(b,-c,h-1,-d,-a,y+1)
   else:
    v=-W(b,-c,h-1,-a-1,-a,y+1)
    if a<v<d:v=-W(b,-c,h-1,-d,-a,y+1)
  except TimeoutError:R(b,u);raise
  R(b,u)
  if v>s:
   s=v;g2=x
   if v>a:
    a=v;f=0
    if a>=d:
     f=1
     if not x[1]:K[y]=x;H2[x]=H2.get(x,0)+h*h
     break
 if len(T)<300000:T[k]=(f,g2,s)
 return s
def B(b,c):
 Y[0]=0;I(b);m=A(b,c)
 if len(m)==1:return m[0],0
 z=None;h=1
 try:
  while True:
   v=[];a=-M
   for x in O(m,b,c,0,z):
    u=P(b,x);s=-W(b,-c,h-1,-M,-a,1);R(b,u);v.append((s,x))
    if s>a:a=s
   v.sort(key=lambda x:-x[0]);z=v[0][1];h+=1
   if h>40:break
 except TimeoutError:pass
 return z,h-1
def X(p,d):
 try:
  return json.load(urllib.request.urlopen(urllib.request.Request(U+p,data=json.dumps(d).encode(),headers={"content-type":"application/json"})))
 except Exception as e:sys.exit(e)
while True:
 g=X("/game",{})
 if g["status"]=="done":break
 T.clear();K.clear();H2.clear()
 while g["status"]=="your_move":
  s=g["position"][:32];b=[{'.':0,'b':1,'B':2,'w':-1,'W':-2}[ch] for ch in s]
  c=1 if g["colour"][0]=="b" else -1
  m,_=B(b,c)
  g=X("/move",{"game":g["game"],"move":"".join(N(x) for x in m[0])})
