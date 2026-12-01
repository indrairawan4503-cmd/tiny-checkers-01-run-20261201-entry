import json,os,sys,urllib.request as U
E=os.environ.get("MAKEFUN_ENV_URL")or sys.exit(1)
def nb(q,d):
 r=q>>2;f=(q&3)*2+r%2;a=r+1-2*(d//2);c=f-1+2*(d%2)
 return a*4+c//2 if 0<=a<8 and 0<=c<8 else -1
S=[nb(q,d) for q in range(32) for d in range(4)]
J=[nb(x,i&3) if x>=0 else -1 for i,x in enumerate(S)]
PM=[-2,10,5,10,3,3,3,1,5,7,7,7,12,18,18,10,16,24,24,18,25,25,25,23,31,33,33,33,0,0,0,-2]
PW=[PM[31-q] for q in range(32)]
KM=[-8,0,4,-4,0,8,4,-4,0,8,12,4,8,16,12,4,4,12,16,8,4,12,8,0,-4,4,8,0,-4,4,0,-8]
R=(0,1,2,3);DT=[(),(0,1),R,(2,3),R]
def ev(b):
 ma=po=mo=0
 for q,p in enumerate(b):
  if not p:continue
  bl=p<3
  if p==1:ma+=100;po+=PM[q]
  elif p==2:ma+=140;po+=KM[q]
  elif p==3:ma-=100;po-=PW[q]
  else:ma-=140;po-=KM[q]
  o=0
  for d in DT[p]:
   t=S[q*4+d]
   if t>=0 and not b[t]:o+=1
  mo+=o if bl else -o
 return ma+po+mo*2
def jp(b,sq,p,pa,cp,out):
 an=False
 for d in DT[p]:
  l=J[sq*4+d]
  if l<0 or b[l]:continue
  m=S[sq*4+d];v=b[m]
  if not v or (v<3)==(p<3):continue
  an=True;b[m]=0;pa.append(l);cp.append(m)
  if p&1 and (l>=28 if p==1 else l<4):out.append((tuple(pa),tuple(cp),True))
  else:jp(b,l,p,pa,cp,out)
  cp.pop();pa.pop();b[m]=v
 if not an and cp:out.append((tuple(pa),tuple(cp),False))
def gen(b,s):
 out=[]
 for q,p in enumerate(b):
  if p and (p<3)==(s>0):
   for d in DT[p]:
    l=J[q*4+d]
    if l>=0 and not b[l]:
     v=b[S[q*4+d]]
     if v and (v<3)!=(p<3):
      b[q]=0;jp(b,q,p,[q],[],out);b[q]=p;break
 if out:return out
 return [((q,t),(),p&1 and (t>=28 if p==1 else t<4)) for q,p in enumerate(b) if p and (p<3)==(s>0) for d in DT[p] for t in (S[q*4+d],) if t>=0 and not b[t]]
def do(b,m):
 pa,cp,cr=m;fr=pa[0];to=pa[-1];pc=b[fr];tk=[b[c] for c in cp]
 for c in cp:b[c]=0
 b[fr]=0;b[to]=pc+1 if cr else pc
 return fr,to,pc,tk,cr,cp
def un(b,u):
 fr,to,pc,tk,cr,cp=u;b[to]=0;b[fr]=pc
 for c,v in zip(cp,tk):b[c]=v
N=[0];CAP=3000;DEP=7;T={};M=10**5
H=[0]*2048
class X(Exception):pass
def ky(m):return m[0][0]*32+m[0][-1]
def sr(b,s,d,a,be,pl,qt):
 N[0]+=1
 if N[0]>CAP:raise X
 if qt>=40:return 0
 e=T.get((bytes(b),s,qt)) if d>0 else None
 if e and e[0]>=d and(e[2]==0 or e[2]==1 and e[1]<=a or e[2]==2 and e[1]>=be):return e[1]
 ms=gen(b,s)
 if not ms:return -99999+pl
 if d<=0:
  st=ev(b)*s
  if st>=be:return be
  if st>a:a=st
  if not ms[0][1]:return a
 tm=e[3] if e else None
 ho=0 if s>0 else 1024
 ms.sort(key=lambda m:-len(m[1]) if d<=0 else 99999 if tm and m[0]==tm[0] else 10000+len(m[1]) if m[1] else 4000 if m[2] else min(H[ho+m[0][0]*32+m[0][-1]],1500),reverse=True)
 ao=a;bm=None
 for i,m in enumerate(ms):
  u=do(b,m);q2=0 if m[1] else qt+1
  if i==0:v=-sr(b,-s,d-1,-be,-a,pl+1,q2)
  else:
   r=1 if i>2 and not m[1] and not m[2] and d>2 else 0
   v=-sr(b,-s,d-1-r,-a-1,-a,pl+1,q2)
   if a<v<be:v=-sr(b,-s,d-1,-be,-v,pl+1,q2)
  un(b,u)
  if v>a:a=v;bm=m
  if a>=be:break
 if bm and not bm[1] and a>=be:H[ho+ky(bm)]+=d*d
 if d>0 and abs(a)<90000:
  if len(T)>6e4:T.clear()
  T[(bytes(b),s,qt)]=(d,a,0 if ao<a<be else 1 if a<=ao else 2,bm)
 return a
def tx(pa):return "".join(chr(97+(q&3)*2+(q>>2)%2)+str((q>>2)+1) for q in pa)
def choose(po,lg):
 if len(lg)==1:return lg[0]
 w=po.split();b=[".bBwW".index(c) for c in w[0]]
 s=1 if w[1]=="b" else -1;qt=int(w[2])
 ms=gen(b,s)
 by={tx(m[0]):m for m in ms}
 if len(by)!=len(lg) or lg[0] not in by:return lg[0]
 bm=by[lg[0]];N[0]=0;rs={}
 def rt(d):
  a=-M;cm=None
  for m in ms:
   u=do(b,m);v=-sr(b,-s,d-1,-M,-a,1,0 if m[1] else qt+1);un(b,u);rs[ky(m)]=v
   if v>a:a=v;cm=m
  return a,cm
 for d in range(1,DEP+1):
  try:
   ms.sort(key=lambda m:-rs.get(ky(m),0))
   a,cm=rt(d)
   if cm is None:break
   bm=cm
  except X:break
 return tx(bm[0])
def post(p,bo):
 q=U.Request(E+p,json.dumps(bo).encode(),{"content-type":"application/json"})
 try:
  with U.urlopen(q) as r:return json.load(r)
 except Exception as e:sys.exit(e)
if __name__=="__main__":
 while True:
  g=post("/game",{})
  if g["status"]=="done":break
  while g["status"]=="your_move":g=post("/move",{"game":g["game"],"move":choose(g["position"],g["legal_moves"])})
