import json as j,os,urllib.request as u,random as r
E=os.environ["MAKEFUN_ENV_URL"]
F="abcdefgh"
DR=(1,1,-1,-1);DF=(-1,1,-1,1)
def T(k):
 o=[]
 for q in range(32):
  a,b=q>>2,(q&3)*2+(q>>2&1);r=[]
  for d in range(4):
   x,y=a+k*DR[d],b+k*DF[d];r.append(x*4+(y>>1)if 0<=x<8 and 0<=y<8 else -1)
  o.append(r)
 return o
S=T(1);J=T(2)
K=(0,1,1,0,0)
Y=lambda p,l:(p==1 and l>=28)or(p==3 and l<4)
D=((),(0,1),(0,1,2,3),(2,3),(0,1,2,3))
def C(b,s,p,t,T,o,m):
 A=0
 for d in D[p]:
  i=S[s][d];l=J[s][d]
  if i>=0 and l>=0:
   q=b[i]
   if q and K[q]!=m and b[l]==0:
    A=1;b[i]=0;b[s]=0;w=Y(p,l);b[l]=p+1 if w else p;t.append(l);T.append(i)
    if w:o.append((tuple(t),tuple(T)))
    else:C(b,l,p,t,T,o,m)
    t.pop();T.pop();b[l]=0;b[i]=q;b[s]=p
 if not A and len(t)>1:o.append((tuple(t),tuple(T)))
def G(b,v):
 m=v==0;c=[]
 for s in range(32):
  p=b[s]
  if p and K[p]==m:C(b,s,p,[s],[],c,m)
 return c or [((s,t),())for s in range(32)if b[s]and K[b[s]]==m for d in D[b[s]]for t in(S[s][d],)if t>=0 and b[t]==0]
V=175;L=(0,100,V,100,V)
PM=tuple(ord(c)-66 for c in "AJFJBBBACGGDFIIEHLLIMPPLQRRRBBBA")
PK=tuple(ord(c)-71 for c in "AGJDGMJDGMPJMSPJJPSMJPMGDJMGDJGA")
def W(b):
 s=t=n=0
 for q in range(32):
  p=b[q]
  if p:
   n+=1;v=L[p];u=q if p<3 else 31-q;z=v+(PM[u]if p&1 else PK[u])
   if p<3:s+=z;t+=v
   else:s-=z;t-=v
 return s+int(t*(24-n)/96)
M=100000;I=10**9
class Ab(Exception):pass
n=0;g=8000;TT={};KL=[[0,0]for _ in range(256)];BM=None
R=r.Random(0xC0FFEE)
Z=[[R.getrandbits(64)for _ in range(32)]for _ in range(5)];ZS=R.getrandbits(64);h=0
def H(b,v):
 x=ZS if v else 0
 for q in range(32):
  p=b[q]
  if p:x^=Z[p][q]
 return x
def O(b,m,t,y,v):
 p,t2=m
 if m==t:return 10**6
 s=0
 if t2:s+=10000+sum(L[b[c]]for c in t2)
 elif KL[y][0]==m or KL[y][1]==m:s+=5000
 return s
def Zx(w,p,t,c,k):
 global h
 h^=Z[w][p[0]]^ZS
 for x,y in zip(t,c):h^=Z[y][x]
 h^=Z[w+1 if k else w][p[-1]]
def U(b,m):
 p,t=m;w=b[p[0]];b[p[0]]=0;c=[b[x]for x in t]
 for x in t:b[x]=0
 k=Y(w,p[-1]);b[p[-1]]=w+1 if k else w;Zx(w,p,t,c,k)
 return(w,k,c)
def D2(b,m,f):
 p,t=m;w,k,c=f;b[p[-1]]=0;b[p[0]]=w
 for x,y in zip(t,c):b[x]=y
 Zx(w,p,t,c,k)
def S2(b,v,d,a,e,y,c):
 global n,BM
 n+=1
 if n&1023==0 and n>g:raise Ab
 if c>=40:return 0
 z=TT.get(h)if c<30 else None;t=None
 if z:
  _,s,f,m=z;t=m
  if z[0]>=d:
   if f==0:return s
   if f==1 and s>=e:return s
   if f==2 and s<=a:return s
 o=G(b,v)
 if not o:return -M+ y
 if d<=0:return X(b,v,a,e,y,c)
 o.sort(key=lambda m:-O(b,m,t,y,v))
 B=-I;bm=None;f2=a
 for m in o:
  f=U(b,m)
  try:q=-S2(b,1-v,d-1,-e,-f2,y+1,0 if m[1]else c+1)
  except Ab:D2(b,m,f);raise
  D2(b,m,f)
  if q>B:B=q;bm=m
  if q>f2:f2=q
  if f2>=e:
   if not m[1]:
    if KL[y][0]!=m:KL[y][1]=KL[y][0];KL[y][0]=m
   break
 fl=2 if B<=a else(1 if B>=e else 0)
 if c<30 and len(TT)<300000:TT[h]=(d,B,fl,bm)
 if y==0:BM=bm
 return B
def X(b,v,a,e,y,c):
 global n
 n+=1
 if n&1023==0 and n>g:raise Ab
 if c>=40:return 0
 m=v==0;o=[]
 for s in range(32):
  p=b[s]
  if p and K[p]==m:C(b,s,p,[s],[],o,m)
 if not o:
  for s in range(32):
   p=b[s]
   if p and K[p]==m:
    for d in D[p]:
     t=S[s][d]
     if t>=0 and b[t]==0:z=W(b);return max(a,z if v==0 else-z)
  return -M+y
 o.sort(key=lambda m:-O(b,m,0,0,0))
 for m in o:
  f=U(b,m)
  try:q=-X(b,1-v,-e,-a,y+1,0)
  except Ab:D2(b,m,f);raise
  D2(b,m,f)
  if q>a:a=q
  if a>=e:break
 return a
def choose(b,v,lt,c):
 global n,g,h,BM
 o=G(b,v);g=min(3600+(24-sum(map(bool,b)))*600,14000);h=H(b,v)
 s=o[0];BM=None
 for d in range(1,40):
  n=0
  try:S2(b,v,d,-I,I,0,c)
  except Ab:break
  if BM:s=BM
 return "".join(F[((x&3)*2+((x>>2)&1))]+str((x>>2)+1)for x in s[0])
def post(p,y):
 q=u.Request(E+p,data=j.dumps(y).encode())
 try:
  with u.urlopen(q)as z:return j.load(z)
 except:exit(1)
def main():
 while True:
  g2=post("/game",{})
  if g2["status"]=="done":break
  while g2["status"]=="your_move":
   p=g2["position"].split();b=[0]*32
   for i,x in enumerate(p[0]):b[i]={"b":1,"B":2,"w":3,"W":4}.get(x,0)
   v=0 if p[1]=="b"else 1;m=choose(b,v,g2["legal_moves"],int(p[2]));g2=post("/move",{"game":g2["game"],"move":m})
main()
