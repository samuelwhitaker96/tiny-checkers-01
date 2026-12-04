import os,sys,json,urllib.request as u
U=os.environ.get("MAKEFUN_ENV_URL")
if not U:sys.exit(1)
N=["abcdefgh"[2*(i%4)+(i//4&1)]+str(i//4+1)for i in range(32)]
A=[0]*32;K=[0]*32
for i in range(32):
 r,k=i//4,i%4;f=2*k+(r&1);A[i]=[0,1,3,6,10,15,22,30][r]+((6-abs(f-3.5)*2)if 2<=r<=5 else 0)+(8 if r==0 else 0);K[i]=int(10-(abs(f-3.5)+abs(r-3.5))*2)
B=[[-1]*4 for _ in range(32)];Y=[[-1]*4 for _ in range(32)]
for i in range(32):
 r,k=i//4,i%4;f=2*k+(r&1)
 for d,(x,y) in enumerate(((1,1),(-1,1),(1,-1),(-1,-1))):
  g,h=f+x,r+y
  if 0<=g<8 and 0<=h<8 and(g+h)%2==0:B[i][d]=h*4+(g-(h&1))//2
  g,h=f+2*x,r+2*y
  if 0<=g<8 and 0<=h<8 and(g+h)%2==0:Y[i][d]=h*4+(g-(h&1))//2
C=12000;E=20000;Nn=0;T={};L=[[None,None]for _ in range(64)]
class X(Exception):pass
def V(b):
 v=0
 for i,p in enumerate(b):
  if p==1:v+=100+A[i]
  elif p==-1:v-=100+A[31-i]
  elif p==2:v+=175+K[i]
  elif p==-2:v-=175+K[31-i]
 return v
def J(b,i,p,s,a,t,o):
 f=0
 for d in((0,1,2,3)if abs(p)==2 else((0,1)if s==1 else(2,3))):
  m=B[i][d];j=Y[i][d]
  if m>=0 and j>=0 and b[m]*s<0 and not b[j]:
   f=1;w=b[m];b[i]=0;b[j]=p;b[m]=0
   if abs(p)==1 and j//4==(7 if s==1 else 0):o.append((a+[j],t+[m]))
   else:J(b,j,p,s,a+[j],t+[m],o)
   b[i]=p;b[j]=0;b[m]=w
 if not f and len(a)>1:o.append((a,t))
def G(b,s):
 c=[]
 for i,p in enumerate(b):
  if p*s>0:J(b,i,p,s,[i],[],c)
 if c:return c
 o=[]
 for i,p in enumerate(b):
  if p*s>0:
   for d in((0,1,2,3)if abs(p)==2 else((0,1)if s==1 else(2,3))):
    j=B[i][d]
    if j>=0 and not b[j]:o.append(([i,j],[]))
 return o
def P(b,m):
 p=b[m[0][0]];b[m[0][0]]=0
 for t in m[1]:b[t]=0
 b[m[0][-1]]=2 if p==1 and m[0][-1]//4==7 else -2 if p==-1 and m[0][-1]//4==0 else p
def W(b,m,p,t):
 b[m[0][0]]=p
 for q,v in zip(m[1],t):b[q]=v
 b[m[0][-1]]=0
def Q(b,s,a,z):
 global Nn
 Nn+=1
 if Nn>C:raise X
 c=[]
 for i,p in enumerate(b):
  if p*s>0:J(b,i,p,s,[i],[],c)
 if not c:return V(b)*s
 f=-10**9;c.sort(key=lambda v:-len(v[1]))
 for v in c:
  p=b[v[0][0]];t=[b[q]for q in v[1]];P(b,v)
  try:r=-Q(b,-s,-z,-a)
  finally:W(b,v,p,t)
  if r>f:f=r
  if r>a:a=r
  if a>=z:break
 return f
def S(b,s,d,a,z,y=0):
 global Nn
 Nn+=1
 if Nn>C:raise X
 if d==0:return Q(b,s,a,z)
 k=(tuple(b),s,d);e=T.get(k)
 if e and e[0]>=d:
  if e[1]>=z:return e[1]
  if e[2]<=a:return e[2]
  a=max(a,e[1])
 m=G(b,s)
 if not m:return-10000-d
 def o(v):
  p=b[v[0][0]];w=1 if abs(p)==1 and v[0][-1]//4==(7 if p==1 else 0)else 0
  return(0 if e and e[3]==v else 1,-len(v[1]),0 if v in L[y]else 1,-w)
 m.sort(key=o);f=-10**9;g=m[0];a0=a
 for n,v in enumerate(m):
  p=b[v[0][0]];t=[b[q]for q in v[1]];P(b,v)
  try:
   if n and d>=3:
    r=-S(b,-s,d-1,-a-1,-a,y+1)
    if a<r<z:r=-S(b,-s,d-1,-z,-a,y+1)
   else:r=-S(b,-s,d-1,-z,-a,y+1)
  finally:W(b,v,p,t)
  if r>f:f=r;g=v
  if r>a:a=r
  if a>=z:
   if not v[1]:
    h=L[y]
    if h[0]!=v:h[1]=h[0];h[0]=v
   break
 if f<=a0:T[k]=(d,-10**9,f,g)
 elif f>=z:T[k]=(d,f,10**9,g)
 else:T[k]=(d,f,f,g)
 if len(T)>200000:T.clear()
 return f
def H(b,s):
 global Nn,C
 o=C
 if sum(1 for p in b if p)<=8:C=E
 m=G(b,s)
 if len(m)==1:C=o;return m[0]
 m.sort(key=lambda v:(-len(v[1]),v[0]));f=m[0]
 for d in range(1,21):
  Nn=0
  try:
   a=-10**9;c=f;w=-10**9
   for v in m:
    p=b[v[0][0]];t=[b[q]for q in v[1]];P(b,v)
    try:r=-S(b,-s,d-1,-10**9,-a,1)
    finally:W(b,v,p,t)
    if r>w:w=r;c=v
    if r>a:a=r
   f=c
   m.remove(f);m.insert(0,f)
  except X:break
 C=o;return f
def R(p,d):
 q=u.Request(U+p,data=json.dumps(d).encode(),headers={"Content-Type":"application/json"})
 try:
  with u.urlopen(q)as r:return json.load(r)
 except u.HTTPError as e:sys.exit(p+": HTTP "+str(e.code))
D={".":0,"b":1,"B":2,"w":-1,"W":-2}
while 1:
 g=R("/game",{})
 if g["status"]=="done":break
 while g["status"]=="your_move":
  b=[D[c]for c in g["position"].split()[0]];s=1 if g["position"].split()[1]=="b"else-1
  v=H(b,s)
  if v is None:sys.exit(1)
  g=R("/move",{"game":g["game"],"move":"".join(N[q]for q in v[0])})
