import os,json,urllib.request as u
M=100000
R=[s//4 for s in range(32)]
F=[0,2,4,6,1,3,5,7]*4
S=[-1]*128;J=[-1]*128
for q in range(32):
 for d,(a,b) in enumerate(((1,-1),(1,1),(-1,-1),(-1,1))):
  r,f=R[q]+a,F[q]+b
  if 0<=r<8 and 0<=f<8:S[q*4+d]=r*4+f//2
  r+=a;f+=b
  if 0<=r<8 and 0<=f<8:J[q*4+d]=r*4+f//2
N=[(0,0,2,4,7,11,16,0)[R[q]]+(3 if 2<=R[q]<6 and 2<=F[q]<6 else 0)-(F[q]%7<1) for q in range(32)]
CR=(0xF0000000,15)
Z=[i*0x9E3779B97F4A7C15 for i in range(1,171)]
T=1<<18;TM=T-1
TK,TD,TS,TV,TC=([0]*T for _ in range(5))
KL=[0]*256;HI=[0]*2048
B=W=K=V=Q=h=n=0
a=0;L=0;U=[]
def ps(t):
 global h
 b=w=k=0;h=0;f=t.split()
 for q,c in enumerate(f[0]):
  v='bBwW'.find(c)
  if ~v:
   if v<2:b|=1<<q
   else:w|=1<<q
   k|=(v&1)<<q
   h^=Z[v*32+q]
 s=f[1]!='b'
 if s:h^=Z[128]
 return b,w,k,s,int(f[2]),h
def jp(st,q,kg,dr,oc,th,tk,o):
 y=0
 for d in dr:
  l=J[q*4+d];m=S[q*4+d]
  if l<0 or oc>>l&1 or not th>>m&1:continue
  y=1;t=tk|1<<m
  if kg<1 and CR[V]>>l&1:o.add((st|l<<5|1024,t))
  else:jp(st,l,kg,dr,oc&~(1<<m),th&~(1<<m),t,o)
 if not y and tk:o.add((st|q<<5,tk))
def gn():
 u,t=(B,W) if V==0 else (W,B);o=B|W;out=set();r=[];m=u
 while m:
  b=m&-m;q=b.bit_length()-1;m^=b
  kg=K>>q&1;dr=(0,1,2,3) if kg else (0,1) if V==0 else (2,3)
  jp(q,q,kg,dr,o^b,t,0,out)
  if not out:
   for d in dr:
    v=S[q*4+d]
    if v>=0 and not o>>v&1:r.append((q|v<<5|1024*(kg<1 and CR[V]>>v&1),0))
 return sorted(out) if out else r
def ev():
 mt=po=0
 for m,sg in((B,1),(W,-1)):
  while m:
   b=m&-m;q=b.bit_length()-1;m^=b
   if K>>q&1:mt+=130*sg
   else:mt+=100*sg;po+=sg*N[q if sg>0 else 31-q]
 s=mt+po+int(mt*(24-B.bit_count()-W.bit_count())/96)
 return s if V==0 else -s
def mk(mv,cp):
 global B,W,K,V,Q,h
 U.append((B,W,K,V,Q,h));f=mv&31;v=mv>>5&31;c=mv>>10&1;u=V;t=u^1;wk=K>>f&1;X=1<<f|1<<v
 cc=cp
 while cc:
  b=cc&-cc;q=b.bit_length()-1;cc^=b;h^=Z[(t*2+(K>>q&1))*32+q]
 h^=Z[(u*2+wk)*32+f];nw=wk|c;h^=Z[(u*2+nw)*32+v];h^=Z[128]
 if u==0:B^=X;W&=~cp
 else:W^=X;B&=~cp
 K&=~cp;K^=X if wk else 1<<v if nw else 0;Q=0 if cp else Q+1;V=t
def un():
 global B,W,K,V,Q,h
 B,W,K,V,Q,h=U.pop()
def od(mv,pl,tm,tc):
 r=[]
 for m,c in mv:
  s=0
  if m==tm and c==tc:s=600
  elif c:s=500+c.bit_count()*4+(m>>10&1)
  elif m>>10&1:s=400
  elif m==KL[pl*2]:s=301
  elif m==KL[pl*2+1]:s=300
  else:s=min(HI[V*1024+(m&1023)],299)
  r.append((-s,m,c))
 r.sort();return[x[1:]for x in r]
def ng(d,al,be,pl):
 global n,a,B,W,K,V,Q,h
 n+=1
 if a or 0<L<=n:a=1;return 0
 if Q>=40:return 0
 mv=gn()
 if not mv:return -M+pl
 if pl>=128 or (d<=0 and not mv[0][1]):return ev()
 k=h^Z[129+Q];sl=k&TM;tm=-1;tc=0
 if TK[sl]==k:
  tm=TV[sl];tc=TC[sl]
  if TD[sl]>=d:return TS[sl]
 o=od(mv,pl,tm,tc);be2=-M;bm,bc=o[0]
 for m,c in o:
  mk(m,c);s=-ng(d-1,-be,-al,pl+1);un()
  if a:return 0
  if s>be2:be2=s;bm=m;bc=c
  if s>al:al=s
  if al>=be:
   if not c and not m>>10&1:
    if KL[pl*2]!=m:KL[pl*2+1]=KL[pl*2];KL[pl*2]=m
    HI[V*1024+(m&1023)]+=d*d+1
   break
 TK[sl],TD[sl],TS[sl],TV[sl],TC[sl]=k,d,be2,bm,bc
 return be2
def rt(mv):
 global n,a,L
 if len(mv)==1:return mv[0],0
 o=[(m,c,0) for m,c in mv];be=o[0];n=0;a=0
 for d in range(1,65):
  L=16000*(d>1);al=-M
  for i,(m,c,_) in enumerate(o):
   mk(m,c);s=-ng(d-1,-M,-al,1);un()
   if a:break
   o[i]=(m,c,s)
   if s>al:al=s
  if a:break
  be=max(o,key=lambda t:t[2])
  if be[2]>=M-128:break
 return (be[0],be[1]),be[2]
def pt(p,b):
 with u.urlopen(u.Request(os.environ["MAKEFUN_ENV_URL"]+p,data=json.dumps(b).encode())) as r:return json.load(r)
def ch(po,lg):
 global B,W,K,V,Q,h
 B,W,K,V,Q,h=ps(po);(m,c),s=rt(gn());f=m&31;v=m>>5&31
 for t in lg:
  pa=[(ord(b)-49)*4+(ord(a)-97)//2 for a,b in zip(t[::2],t[1::2])]
  if pa[0]!=f or pa[-1]!=v:continue
  if c==0:
   if len(pa)==2:return t
   continue
  z=0;ok=1
  for x,y in zip(pa,pa[1:]):
   if abs(R[x]-R[y])!=2:ok=0;break
   z|=1<<((R[x]+R[y])//2*4+((F[x]+F[y])//2>>1))
  if ok and z==c:return t
 return lg[0]
if __name__=="__main__":
 while True:
  g=pt("/game",{})
  if g["status"]=="done":break
  while g["status"]=="your_move":
   m=ch(g["position"],g["legal_moves"]);g=pt("/move",{"game":g["game"],"move":m})
