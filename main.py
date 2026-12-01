import json,os,sys,urllib.request as u
E=os.environ.get("MAKEFUN_ENV_URL") or sys.exit("no env")
def P(p,b):
 q=u.Request(E+p,data=json.dumps(b).encode(),headers={"content-type":"application/json"})
 try:
  with u.urlopen(q) as r:return json.load(r)
 except Exception as e:sys.exit(f"{p}:{e}")
S=[];J=[];NM=[]
for s in range(32):
 r=s//4;f=s%4*2+r%2;NM.append("abcdefgh"[f]+str(r+1))
 for a,b in((1,-1),(1,1),(-1,-1),(-1,1)):
  x,y=r+a,f+b;S.append(x*4+y//2 if 0<=x<8 and 0<=y<8 else -1)
  x+=a;y+=b;J.append(x*4+y//2 if 0<=x<8 and 0<=y<8 else -1)
MV=[0,100,140,-100,-140]
W=[0]*160
for i in range(32):
 r=i//4;f=i%4*2+r%2;c=3-abs(2*f-7)//2
 W[32+i]=100+r*5+c+(8 if r==0 else 0)
 W[64+i]=140+c*2
 W[96+i]=-100-(7-r)*5-c-(8 if r==7 else 0)
 W[128+i]=-140-c*2
def V(b,t):
 s=0;n=0;m=0
 for i,p in enumerate(b):
  if p:s+=W[p*32+i];m+=MV[p];n+=1
 s+=m*(24-n)//24
 return (s if t==0 else -s)+4
def D(b,s,t,pa,ca,out):
 p=b[s];a=0
 for d in range(4):
  if p&1 and d//2!=(p>2):continue
  x=S[s*4+d]
  if x<0:continue
  e=b[x]
  if e and (e>2)==(t==0):
   j=J[s*4+d]
   if j>=0 and b[j]==0:
    a=1;w=b[x];b[x]=0;b[s]=0;b[j]=p;pa.append(j);ca.append((x,w))
    if p&1 and (j>=28 if t==0 else j<4):out.append((tuple(pa),tuple(ca)))
    else:D(b,j,t,pa,ca,out)
    pa.pop();ca.pop();b[j]=0;b[x]=w;b[s]=p
 if not a and len(pa)>1:out.append((tuple(pa),tuple(ca)))
def C(b,t):
 o=[]
 for s in range(32):
  p=b[s]
  if p and (p>2)!=(t==0):
   for d in range(4):
    if p&1 and d//2!=(p>2):continue
    x=S[s*4+d]
    if x>=0:
     e=b[x]
     if e and (e>2)==(t==0):
      j=J[s*4+d]
      if j>=0 and b[j]==0:D(b,s,t,[s],[],o);break
 return o
def G(b,t):
 c=C(b,t)
 if c:return c
 o=[]
 for s in range(32):
  p=b[s]
  if p and (p>2)!=(t==0):
   for d in range(4):
    if p&1 and d//2!=(p>2):continue
    x=S[s*4+d]
    if x>=0 and b[x]==0:o.append(((s,x),()))
 return o
def A(b,mv,t):
 pa,ca=mv;o=b[pa[0]];p=o
 for x,w in ca:b[x]=0
 b[pa[0]]=0;e=pa[-1]
 if p&1 and (e>=28 if t==0 else e<4):p+=1
 b[e]=p;return o
def U(b,mv,t,o):
 pa,ca=mv;b[pa[-1]]=0
 for x,w in ca:b[x]=w
 b[pa[0]]=o
N=[0];F=[0];TT={};Y=[0]*1024;BU=25000
def Q(b,t,a,bb,q):
 N[0]+=1
 if N[0]>BU:F[0]=1;return 0
 if q>=40:return 0
 s=V(b,t)
 if s>=bb:return bb
 if s>a:a=s
 ms=C(b,t)
 if not ms:return -10000 if not G(b,t) else a
 ms.sort(key=lambda m:-len(m[1]))
 for mv in ms:
  o=A(b,mv,t);s=-Q(b,1-t,-bb,-a,0);U(b,mv,t,o)
  if F[0]:return 0
  if s>a:a=s
  if a>=bb:break
 return a
def H(b,t,d,a,bb,q):
 N[0]+=1
 if N[0]>BU:F[0]=1;return 0
 if q>=40:return 0
 ms=G(b,t)
 if not ms:return -10000
 if d<=0:return Q(b,t,a,bb,q)
 k=(bytes(b),t);e=TT.get(k);tm=None;ao=a;bo=bb
 if e and e[0]>=d:
  if e[2]==0:return e[1]
  if e[2]==1:a=max(a,e[1])
  elif e[2]==2:bb=min(bb,e[1])
  if a>=bb:return e[1]
  tm=e[3]
 def rk(mv):
  pa,ca=mv;r=len(ca)*1000
  p=b[pa[0]]
  if p&1 and (pa[-1]>=28 if t==0 else pa[-1]<4):r+=500
  if tm and mv==tm:r+=10000
  return -r-Y[pa[0]*32+pa[-1]]
 ms.sort(key=rk)
 best=-10001;bm=ms[0]
 for mv in ms:
  o=A(b,mv,t);s=-H(b,1-t,d-1,-bb,-a,0 if mv[1] else q+1);U(b,mv,t,o)
  if F[0]:return 0
  if s>best:best=s;bm=mv
  if best>a:a=best
  if a>=bb:Y[mv[0][0]*32+mv[0][-1]]+=d*d;break
 TT[k]=(d,best,1 if best>=bo else 2 if best<=ao else 0,bm)
 return best
def R(b,t,q):
 ms=G(b,t)
 if len(ms)==1:return "".join(NM[s] for s in ms[0][0])
 TT.clear();best=ms[0];N[0]=0
 for d in range(1,13):
  F[0]=0
  ms.sort(key=lambda mv:(mv!=best,-len(mv[1])))
  a=-10001;bs=-10001;bm=None
  for mv in ms:
   o=A(b,mv,t);s=-H(b,1-t,d-1,-10001,-a,0 if mv[1] else q+1);U(b,mv,t,o)
   if F[0]:break
   if s>bs:bs=s;bm=mv
   if s>a:a=s
  if F[0] or bm is None:break
  best=bm
 return "".join(NM[s] for s in best[0])
while True:
 g=P("/game",{})
 if g["status"]=="done":break
 while g["status"]=="your_move":
  pos=g["position"];leg=g["legal_moves"]
  b=[".bBwW".index(c) for c in pos[:32]]
  f=pos.split();t=0 if f[1]=="b" else 1;q=int(f[2])
  mv=R(b,t,q)
  if mv not in leg:mv=max(leg,key=len)
  g=P("/move",{"game":g["game"],"move":mv})
