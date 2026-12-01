import json,os,sys,urllib.request
E=os.environ.get("MAKEFUN_ENV_URL")or sys.exit("no env")
F="abcdefgh"
def nb(q,d):
 r=q>>2;f=(q&3)*2+r%2;a=r+1-2*(d//2);c=f-1+2*(d%2)
 return a*4+c//2 if 0<=a<8 and 0<=c<8 else -1
S=[nb(q,d) for q in range(32) for d in range(4)]
J=[nb(x,i&3) if x>=0 else -1 for i,x in enumerate(S)]
A=[0,4,9,15,22,30,39,50];C=(13,14,17,18)
PM=[A[q>>2]+(8 if q in C else 0) for q in range(32)]
PW=[PM[(7-(q>>2))*4+(q&3)] for q in range(32)]
R=(0,1,2,3);DT=[(),(0,1),R,(2,3),R]
def ev(b):
 ma=po=mb=mw=kb=kw=nb=nw=0
 for q,p in enumerate(b):
  if not p:continue
  if p==1:ma+=100;po+=PM[q];nb+=1
  elif p==2:ma+=178;po+=6 if q in C else 0;kb+=1
  elif p==3:ma-=100;po-=PW[q];nw+=1
  else:ma-=178;po-=6 if q in C else 0;kw+=1
  o=0;bl=p<3
  for d in DT[p]:
   t=S[q*4+d]
   if t<0:continue
   v=b[t]
   if not v:o+=1
   elif (v<3)!=bl and J[q*4+d]>=0 and not b[J[q*4+d]]:o+=2
  if bl:mb+=o
  else:mw+=o
 n=nb+nw+kb+kw
 s=ma+po+(mb-mw)*3
 if n<=7:s+=(kb-kw)*18
 return s+ma*(24-n)//240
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
 out=[];st=[]
 for q,p in enumerate(b):
  if p and (p<3)==(s>0):
   for d in DT[p]:
    l=J[q*4+d]
    if l>=0 and not b[l]:
     v=b[S[q*4+d]]
     if v and (v<3)!=(p<3):
      b[q]=0;jp(b,q,p,[q],[],out);b[q]=p;break
   else:
    for d in DT[p]:
     t=S[q*4+d]
     if t>=0 and not b[t]:st.append(((q,t),(),p&1 and (t>=28 if p==1 else t<4)))
 return out or st
def do(b,m):
 pa,cp,cr=m;fr=pa[0];to=pa[-1];pc=b[fr];tk=[b[c] for c in cp]
 for c in cp:b[c]=0
 b[fr]=0;b[to]=pc+1 if cr else pc
 return fr,to,pc,tk,cr,cp
def un(b,u):
 fr,to,pc,tk,cr,cp=u;b[to]=0;b[fr]=pc
 for c,v in zip(cp,tk):b[c]=v
N=[0];CAP=4000;DEP=7;T={}
class X(Exception):pass
def qs(b,s,a,be,pl,qt):
 N[0]+=1
 if N[0]>CAP:raise X
 if qt>=40:return 0
 st=ev(b)*s+4
 if st>=be:return be
 if st>a:a=st
 ms=gen(b,s)
 if not ms:return -99999+pl
 if not ms[0][1]:return st
 ms.sort(key=lambda m:-len(m[1]))
 for m in ms:
  u=do(b,m);v=-qs(b,-s,-be,-a,pl+1,0);un(b,u)
  if v>a:a=v
  if a>=be:return be
 return a
def sr(b,s,d,a,be,pl,qt):
 N[0]+=1
 if N[0]>CAP:raise X
 if qt>=40:return 0
 ky=(bytes(b),s);e=T.get(ky)
 if e and e[0]>=d:
  if e[2]==0:return e[1]
  if e[2]==1 and e[1]<=a:return e[1]
  if e[2]==2 and e[1]>=be:return e[1]
 ms=gen(b,s)
 if not ms:return -99999+pl
 if d<=0:return qs(b,s,a,be,pl,qt)
 ms.sort(key=lambda m:-len(m[1]))
 if e and e[3] in ms:ms.insert(0,ms.pop(ms.index(e[3])))
 ao=a;bm=None
 for m in ms:
  u=do(b,m);v=-sr(b,-s,d-1,-be,-a,pl+1,0 if m[1] else qt+1);un(b,u)
  if v>a:a=v;bm=m
  if a>=be:break
 if abs(a)<90000:
  if len(T)>60000:T.clear()
  T[ky]=(d,a,0 if ao<a<be else 1 if a<=ao else 2,bm)
 return a
def tx(pa):return "".join(F[(q&3)*2+(q>>2)%2]+str((q>>2)+1) for q in pa)
def choose(po,lg):
 if len(lg)==1:return lg[0]
 w=po.split();b=[".bBwW".index(c) for c in w[0]]
 s=1 if w[1]=="b" else -1;qt=int(w[2])
 ms=gen(b,s)
 by={tx(m[0]):m for m in ms}
 if len(by)!=len(lg) or lg[0] not in by:return lg[0]
 bm=by[lg[0]];N[0]=0
 for d in range(1,DEP+1):
  try:
   a=-10**9;cm=None
   for m in ms:
    u=do(b,m);v=-sr(b,-s,d-1,-10**9,-a,1,0 if m[1] else qt+1);un(b,u)
    if v>a:a=v;cm=m
   bm=cm;ms.insert(0,ms.pop(ms.index(bm)))
  except X:break
 return tx(bm[0])
def post(p,bo):
 q=urllib.request.Request(E+p,data=json.dumps(bo).encode(),headers={"content-type":"application/json"})
 try:
  with urllib.request.urlopen(q) as r:return json.load(r)
 except Exception as e:sys.exit(e)
if __name__=="__main__":
 while True:
  g=post("/game",{})
  if g["status"]=="done":break
  while g["status"]=="your_move":
   g=post("/move",{"game":g["game"],"move":choose(g["position"],g["legal_moves"])})
