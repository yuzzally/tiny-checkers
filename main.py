import os,json,urllib.request as u
U=os.environ["MAKEFUN_ENV_URL"]
def post(p,b):
 return json.load(u.urlopen(u.Request(U+p,data=json.dumps(b).encode())))
PM="$##$#$$#%''%'++')//)-55-3==3CCCC"
PK="!##!#%%#%''%'))''))'%''%#%%#!##!"
DL=(4,3,-4,-5);FL="acegbdfh"*4
def parse(p):
 s=p.split();z=[0]*4
 for i,ch in enumerate(s[0]):
  j="bBwW".find(ch)
  if j>=0:z[j]|=1<<i
 return z+[0 if s[1]=='b' else 1,int(s[2])]
def gen(bm,bk,wm,wk,sd):
 if sd==0:O=(bm,bk);E=(wm,wk);fw=(0,1);cr=7
 else:O=(wm,wk);E=(bm,bk);fw=(2,3);cr=0
 em,ek=E;en=em|ek;om,ok=O;own=om|ok;oc=bm|bk|wm|wk;caps=[];qui=[];p=own
 while p:
  t=p&-p;s=t.bit_length()-1;p^=t;kg=(ok>>s)&1;ds=(0,1,2,3) if kg else fw;rest=own^t
  st=[(s,(s,),en,())]
  while st:
   q,pa,e,cp=st.pop();ex=0;rq=q>>2;fq=(q&3)*2+(rq&1)
   for d in ds:
    m=q+DL[d]+(rq&1);l=q+2*DL[d]+1
    if (rq<6 if d<2 else rq>1) and (fq<6 if d%2==0 else fq>1) and (e>>m)&1 and not((rest>>l)&1) and not((e>>l)&1):
     ex=1
     if not kg and (l>>2)==cr:caps.append((pa+(l,),cp+(m,)))
     else:st.append((l,pa+(l,),e^(1<<m),cp+(m,)))
   if not ex and len(pa)>1:caps.append((pa,cp))
  rq=s>>2;fq=(s&3)*2+(rq&1)
  for d in ds:
   m=s+DL[d]+(rq&1)
   if (rq<7 if d<2 else rq>0) and (fq<7 if d%2==0 else fq>0) and not((oc>>m)&1):qui.append(((s,m),()))
 out=[]
 for pa,cp in(caps if caps else qui):
  a=pa[0];z=pa[-1];cv=0;cn=0
  if (ok>>a)&1:om2=om;ok2=ok^(1<<a)^(1<<z)
  elif (z>>2)==cr:om2=om^(1<<a);ok2=ok|(1<<z);cn=1
  else:om2=om^(1<<a)^(1<<z);ok2=ok
  em2=em;ek2=ek
  for c in cp:
   if (em>>c)&1:em2^=1<<c;cv+=100
   else:ek2^=1<<c;cv+=175
  if sd==0:B,K,W,J=om2,ok2,em2,ek2
  else:B,K,W,J=em2,ek2,om2,ok2
  out.append((B,K,W,J,"".join(FL[x]+str((x>>2)+1) for x in pa),cv,cn,a,z))
 return out
def ev(bm,bk,wm,wk):
 s=0
 for b,pm,sg,v in((bm,PM,1,100),(wm,PM,-1,100),(bk,PK,1,175),(wk,PK,-1,175)):
  while b:
   t=b&-b;i=t.bit_length()-1;b^=t;s+=sg*(v+ord(pm[i if sg>0 else 31-i])-33)
 n=(bm|bk|wm|wk).bit_count()
 return s*(88-n)//64
TT={};KL=[["",""]for _ in range(64)];ND=0;BD=10000
class CUT(Exception):pass
def qs(bm,bk,wm,wk,sd,a,b,pl,nc):
 global ND
 ND+=1
 if ND>=BD:raise CUT
 ms=gen(bm,bk,wm,wk,sd)
 if not ms:return -10000+pl-RP
 if nc>=40 or pl>=400:return 0
 st=ev(bm,bk,wm,wk)
 if sd:st=-st
 if st>=b:return b
 if st>a:a=st
 for m in sorted((m for m in ms if m[5]),key=lambda m:-m[5]):
  v=-qs(m[0],m[1],m[2],m[3],1-sd,-b,-a,pl+1,0)
  if v>a:a=v
  if a>=b:return a
 return a
def sr(bm,bk,wm,wk,sd,d,a,b,pl,nc):
 global ND
 ND+=1
 if ND>=BD:raise CUT
 if nc>=40 or pl>=400:return 0
 if d<=0:return qs(bm,bk,wm,wk,sd,a,b,pl,nc)
 ms=gen(bm,bk,wm,wk,sd)
 if not ms:return -10000+pl-RP
 k=(bm,bk,wm,wk,sd);e=TT.get(k);a0=a
 if e and e[0]>=d:
  v=e[2]
  if e[1]==0 or (e[1]==1 and v>=b) or (e[1]==2 and v<=a):return v
  if e[1]==1:a=max(a,v)
  else:b=min(b,v)
 kl=KL[pl-RP]
 ms.sort(key=lambda m:-(m[5]*10+(9000 if m[4]==kl[0] else 8000 if m[4]==kl[1] else 0)))
 best=-10**5
 for j,m in enumerate(ms):
  n2=0 if m[5] else nc+1;dd=d-1
  if j>=3 and d>=3 and not(m[5] or m[6]):dd=d-2
  if j==0:v=-sr(m[0],m[1],m[2],m[3],1-sd,d-1,-b,-a,pl+1,n2)
  else:
   v=-sr(m[0],m[1],m[2],m[3],1-sd,dd,-a-1,-a,pl+1,n2)
   if a<v<b:v=-sr(m[0],m[1],m[2],m[3],1-sd,d-1,-b,-a,pl+1,n2)
  if v>best:best=v
  if v>a:a=v
  if a>=b:
   if not m[5] and kl[0]!=m[4]:kl[1]=kl[0];kl[0]=m[4]
   break
 TT[k]=(d,1 if best>=b else 0 if best>a0 else 2,best)
 return best
def pick(bm,bk,wm,wk,sd,pl,nc,g):
 global ND,RP,BD
 if len(g)==1:return g[0]
 RP=pl;ND=0;n=(bm|bk|wm|wk).bit_count();BD=10000+(24-n)*300
 ms=gen(bm,bk,wm,wk,sd)
 ms.sort(key=lambda m:-m[5])
 best=ms[0][4]
 for d in range(1,14):
  try:
   a=-99999;b=99999;bi=0
   for j,m in enumerate(ms):
    n2=0 if m[5] else nc+1
    v=-sr(m[0],m[1],m[2],m[3],1-sd,d-1,-b,-a,pl+1,n2)
    if v>a:a=v;bi=j
   ms.insert(0,ms.pop(bi));best=ms[0][4]
  except CUT:break
 return best if best in g else g[0]
while True:
 g=post("/game",{})
 if g["status"]=="done":break
 while g["status"]=="your_move":
  bm,bk,wm,wk,sd,nc=parse(g["position"])
  g=post("/move",{"game":g["game"],"move":pick(bm,bk,wm,wk,sd,g["plies"],nc,g["legal_moves"])})
