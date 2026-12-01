import json,os,urllib.request as u
E=os.environ["MAKEFUN_ENV_URL"]
R=[i//4 for i in range(32)]
F=[(i%4)*2+(i//4)%2 for i in range(32)]
V=[6,3,6,9,12,15,30,21]
def nb(i,a,b):
 r=R[i]+a;f=F[i]+b
 return 4*r+(f-r%2)//2 if 0<=r<8 and 0<=f<8 else -1
D=[[nb(i,a,b) for a,b in((1,1),(1,-1),(-1,1),(-1,-1))] for i in range(32)]
def gen(P,O,K,bl):
 m=[];n=[]
 def jp(s,P,O,kg,cap,st):
  a=0
  for x in range(4):
   if not kg and(x>1)==bl:continue
   d=D[s][x]
   if d<0 or not O>>d&1:continue
   t=D[d][x]
   if t<0 or(P|O)>>t&1:continue
   a=1;A=P^(1<<s)^(1<<t);B=O^(1<<d)
   if not kg and((bl and t>27)or(not bl and t<4)):m.append((st,t,cap|(1<<d),1));continue
   jp(t,A,B,kg,cap|(1<<d),st)
  if not a and cap:m.append((st,s,cap,0))
 q=P
 while q:
  b=q&-q;q^=b;i=b.bit_length()-1;kg=K>>i&1;jp(i,P,O,kg,0,i)
  for x in range(4):
   if not kg and(x>1)==bl:continue
   t=D[i][x]
   if t>=0 and not(P|O)>>t&1:n.append((i,t,0,1 if not kg and((bl and t>27)or(not bl and t<4))else 0))
 return m or n
def ap(P,O,K,m):
 f,t,c,cr=m;P^=(1<<f)^(1<<t);O^=c;K&=~c
 if K>>f&1:K^=(1<<f)^(1<<t)
 elif cr:K|=1<<t
 return P,O,K
def ev(P,O,K,bl):
 n=(P|O).bit_count();v=175 if n>12 else 190 if n>6 else 210;s=0;m=0;o=P|O
 for B,g in((P,1),(O,-1)):
  q=B
  while q:
   b=q&-q;q^=b;i=b.bit_length()-1;r=R[i];k=K>>i&1;c=(0x66000>>i)&1
   if k:s+=g*(v+10*c-5*(F[i]%7==0));m+=g*v
   else:s+=g*(100+8*c+(V[r]if bl==(g>0)else V[7-r]));m+=g*100
   for j in(D[i] if k else D[i][:2] if bl==(g>0)else D[i][2:]):
    if j>=0 and not o>>j&1:s+=g*2
 return s+int(4*m/(n+4))
class A(Exception):pass
N=[0,0];TT={};BD=8000
def sr(P,O,K,bl,d,a,b,h,p):
 N[0]+=1;N[1]+=1
 if N[0]>BD or N[1]>12e6 and d>0:raise A
 if h>=40:return 0
 k=P|O<<32|K<<64|h<<96|bl<<103|p<<104
 e=TT.get(k)
 if e and e[1]>=d:
  if e[2]==0:return e[0]
  if e[2]==1 and e[0]>=b:return e[0]
  if e[2]==2 and e[0]<=a:return e[0]
 ms=gen(P,O,K,bl)
 if not ms:return-30000+p
 if p>=400:return 0
 if d<=0 and not ms[0][2]:return ev(P,O,K,bl)
 ms.sort(key=lambda m:(-m[2].bit_count(),-m[3]))
 if e and e[3]in ms:ms.remove(e[3]);ms.insert(0,e[3])
 bs=-99999;bm=None;al=a
 for m in ms:
  X,Y,Z=ap(P,O,K,m)
  s=-sr(Y,X,Z,not bl,d-1 if d>0 else 0,-b,-al,0 if m[2]else h+1,p+1)
  if s>bs:bs=s;bm=m
  if s>al:al=s
  if al>=b:break
 if len(TT)>65535:TT.clear()
 TT[k]=(bs,d,1 if bs>=b else 2 if bs<=a else 0,bm)
 return bs
def qi(t):
 r=int(t[1])-1
 return 4*r+((ord(t[0])-97)-(r&1))//2
def rap(P,O,K,bl,mv):
 q=[qi(mv[i:i+2])for i in range(0,len(mv),2)];f=q[0];t=q[-1]
 for a,b in zip(q,q[1:]):
  if R[a]-R[b]in(2,-2):
   r=(R[a]+R[b])//2;e=(F[a]+F[b])//2;j=4*r+(e-r%2)//2;O^=1<<j;K&=~(1<<j)
 P^=(1<<f)^(1<<t)
 if K>>f&1:K^=(1<<f)^(1<<t)
 elif(bl and t>27)or(not bl and t<4):K|=1<<t
 return P,O,K
def ps(s):
 P=O=K=0
 for i,c in enumerate(s):
  if c=='b':P|=1<<i
  elif c=='B':P|=1<<i;K|=1<<i
  elif c=='w':O|=1<<i
  elif c=='W':O|=1<<i;K|=1<<i
 return P,O,K
def chs(P,O,K,bl,lg,h,p):
 lg.sort()
 if len(lg)==1:return lg
 ch=[]
 for mv in lg:
  X,Y,Z=rap(P,O,K,bl,mv);ch.append([mv,Y,X,Z,0 if Y.bit_count()<O.bit_count()else h+1,0])
 N[0]=0;best=lg[0]
 for d in range(1,13):
  try:
   al=-30001;bs=-99999;bb=ch[0][0]
   for c in ch:
    s=-sr(c[1],c[2],c[3],not bl,d-1,-30001,-al,c[4],p+1);c[5]=s
    if s>bs:bs=s;bb=c[0]
    if s>al:al=s
   ch.sort(key=lambda c:-c[5]);best=bb
   if bs>29e3:break
  except A:break
 return[best]+[c[0]for c in ch if c[0]!=best]
def post(p,b):
 r=u.Request(E+p,json.dumps(b).encode())
 try:
  with u.urlopen(r,timeout=60)as x:return json.load(x)
 except Exception as e:return 0 if getattr(e,"code",0)==400 else None
G=[0];C=0;g=0
while True:
 if not g:
  for _ in range(10):
   g=post("/game",{})
   if g:break
  else:break
 if g["status"]=="done":break
 if g["status"]!="your_move":g=0;continue
 if g["game"]!=G[0]:TT.clear();G[0]=g["game"]
 s=g["position"].split();P,O,K=ps(s[0]);bl=g["colour"]=="black"
 if not bl:P,O=O,P
 rk=chs(P,O,K,bl,g["legal_moves"],int(s[2]),g["plies"])
 for mv in rk:
  r=post("/move",{"game":g["game"],"move":mv})
  if r:g=r;C=0;break
  if r==0:continue
  C+=1
  g=post("/game",{})or g;break
 else:g=0
 if C>9:break
