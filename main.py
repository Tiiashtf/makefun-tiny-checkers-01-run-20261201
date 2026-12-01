import json,os,urllib.request as u
U=os.environ["MAKEFUN_ENV_URL"]
F="abcdefgh"
S=[-1]*128;J=S[:]
A=[];K=[]
for s in range(32):
 r=s//4;f=(s%4)*2+r%2
 for d in range(4):
  dr=1 if d<2 else -1;df=1 if d%2 else -1
  a=r+dr;b=f+df
  if 0<=a<8 and 0<=b<8:S[s*4+d]=a*4+b//2
  a+=dr;b+=df
  if 0<=a<8 and 0<=b<8:J[s*4+d]=a*4+b//2
 v=[0,0,2,4,7,11,16,0][r]
 if 2<=r<=5 and 2<=f<=5:v+=3
 if f%7==0:v-=1
 if r==0:v+=[0,0,8,0,4,0,8,0][f]
 A.append(v);K.append(3*(min(f,7-f)+min(r,7-r))-6)
T={};L=[0]*256;H={};N=0;O=0;Z=100000
AB=Exception
def nm(s):return F[(s%4)*2+(s//4)%2]+str(s//4+1)
def ps(p):return tuple(sum(1<<i for i,c in enumerate(p.split()[0]) if c==k) for k in "bBwW")
def gn(bm,bk,wm,wk,sd):
 om=bm if sd==0 else wm;ok=bk if sd==0 else wk
 oc=bm|bk|wm|wk;en=(wm|wk) if sd==0 else (bm|bk);cp=[]
 def jp(s,ey,oc,kg,ph,cm,a,b):
  f=0
  for d in range(a,b):
   m=S[s*4+d];l=J[s*4+d]
   if m>=0 and l>=0 and ey>>m&1 and not oc>>l&1:
    f=1
    if not kg and (l>=28 if sd==0 else l<4):cp.append((ph+(l,),cm|1<<m))
    else:jp(l,ey&~(1<<m),oc&~(1<<m),kg,ph+(l,),cm|1<<m,a,b)
  if not f and len(ph)>1:cp.append((ph,cm))
 m=om|ok
 while m:
  l=m&-m;s=l.bit_length()-1;m^=l
  kg=(ok>>s)&1;a,b=(0,4) if kg else ((0,2) if sd==0 else (2,4))
  jp(s,en,oc&~(1<<s),kg,(s,),0,a,b)
 if cp:return cp
 st=[]
 m=om|ok
 while m:
  l=m&-m;s=l.bit_length()-1;m^=l
  kg=(ok>>s)&1;a,b=(0,4) if kg else ((0,2) if sd==0 else (2,4))
  for d in range(a,b):
   t=S[s*4+d]
   if t>=0 and not oc>>t&1:st.append(((s,t),0))
 return st
def ap(b,sd,mv):
 ph,cm=mv;c=list(b);a=ph[0];z=ph[-1];i=sd*2
 if c[i]>>a&1:
  c[i]&=~(1<<a)
  if (z>=28 if sd==0 else z<4):c[i+1]|=1<<z
  else:c[i]|=1<<z
 else:c[i+1]&=~(1<<a);c[i+1]|=1<<z
 j=2-i;c[j]&=~cm;c[j+1]&=~cm
 return tuple(c)
def ev(b):
 m=0;p=0;n=0
 for x,t,v in((b[0],A,100),(b[1],K,140),(b[2],A,-100),(b[3],K,-140)):
  while x:
   l=x&-x;i=l.bit_length()-1;m+=v;p+=v//abs(v)*t[i if v>0 else 31-i];x^=l;n+=1
 return m+p+m*(24-n)//64
def qs(b,sd,al,be,pl,nc):
 global N
 N+=1
 if N>G:raise AB
 if nc>=40:return 0
 s=ev(b)
 if sd:s=-s
 s+=6
 if pl>48:return s
 if s>=be:return be
 if s>al:al=s
 mv=gn(b[0],b[1],b[2],b[3],sd)
 if not mv:return -Z+pl
 if not mv[0][1]:return al
 mv.sort(key=lambda m:-len(m[0]))
 for m in mv:
  v=-qs(ap(b,sd,m),1-sd,-be,-al,pl+1,0)
  if v>al:al=v
  if al>=be:break
 return al
def sr(b,sd,d,al,be,pl,nc):
 global N
 N+=1
 if N>G:raise AB
 if nc>=40:return 0
 key=b+(sd,nc);e=T.get(key);tm=None
 if e and e[0]>=d:
  _,fl,v,tm=e
  if fl==0:return v
  if fl==1 and v>=be:return v
  if fl==2 and v<=al:return v
 mv=gn(b[0],b[1],b[2],b[3],sd)
 if not mv:return -Z+pl
 if d==0:return qs(b,sd,al,be,pl,nc)
 def os(m):
  p,c=m;s=(len(p)-1)*100
  if tm and m==tm:s+=10000
  if p==L[2*pl]or p==L[2*pl+1]:s+=50
  return -(s+H.get((sd,p[0],p[-1]),0)//16)
 mv.sort(key=os)
 a0=al;bv=-Z;best=None
 for m in mv:
  v=-sr(ap(b,sd,m),1-sd,d-1,-be,-al,pl+1,0 if m[1] else nc+1)
  if v>bv:bv=v;best=m
  if v>al:al=v
  if al>=be:
   if not m[1]:
    if L[2*pl]!=m[0]:L[2*pl+1]=L[2*pl];L[2*pl]=m[0]
    k=(sd,m[0][0],m[0][-1]);H[k]=H.get(k,0)+d*d
   break
 T[key]=(d,2 if bv<=a0 else 1 if bv>=be else 0,bv,best)
 if len(T)>25e4:T.clear()
 return bv
def ch(b,sd,legal,nc,pl):
 global N,G,O
 ms=gn(b[0],b[1],b[2],b[3],sd)
 if set("".join(nm(s) for s in m[0]) for m in ms)!=set(legal):return legal[0]
 G=(25000,12000,6000)[(pl>80)+(pl>160)]
 if O>2e7:G=2000
 N=0;best=ms[0]
 for d in range(1,13):
  try:
   al=-Z;be=Z;bv=-Z;cur=None
   ms.sort(key=lambda m:0 if m==best else 1)
   for m in ms:
    v=-sr(ap(b,sd,m),1-sd,d-1,-be,-al,1,0 if m[1] else nc+1)
    if v>bv:bv=v;cur=m
    if v>al:al=v
   best=cur
   if bv>Z-50:break
  except AB:break
 O+=N
 return "".join(nm(s) for s in best[0])
def po(p,body):
 with u.urlopen(u.Request(U+p,data=json.dumps(body).encode())) as r:return json.load(r)
if __name__=="__main__":
 while 1:
  g=po("/game",{})
  if g["status"]=="done":break
  while g["status"]=="your_move":
   p=g["position"].split();b=ps(g["position"]);sd="bw".index(p[1])
   g=po("/move",{"game":g["game"],"move":ch(b,sd,g["legal_moves"],int(p[2]),g["plies"])})
