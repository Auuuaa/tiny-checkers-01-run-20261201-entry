import json,os
from urllib.request import*
def ps(p,b={}):return json.load(urlopen(U+p,json.dumps(b).encode()))
U=os.environ['MAKEFUN_ENV_URL']
M=10**5;I=252645135;Z=2**32-1;K=Z^I;O=1886417008;R=O>>3
sh=lambda v,d:((v&I)<<4|(v&O)<<5)&Z if d==0 else(((v&R)<<3|(v&K)<<4)&Z if d==1 else((v&I)>>4|(v&O)>>3 if d==2 else(v&R)>>5|(v&K)>>4))
A=(-1,8,4,8,0,0,0,-1,1,5,5,2,4,7,7,3,6,10,10,7,11,14,14,10,15,16,16,16,0,0,0,-1)
J=(-6,0,3,-3,0,6,3,-3,0,6,9,3,6,12,9,3,3,9,12,6,3,9,6,0,-3,3,6,0,-3,3,0,-6)
T=[[sh(1<<q,d).bit_length()-1 for d in range(4)]for q in range(32)]
B=C=W=X=E=F=N=S=Q=Y=0
P=[];D={};L=[None]*129
nd=0;lm=0;ab=0
def pp(o,y):
 global B,C,W,X,E,F,N,S,Q,Y
 s=o.split();B=C=W=X=E=F=N=0
 for i,t in enumerate(s[0]):
  v=1<<i
  if t=='b':B|=v;E+=100+A[i];F+=100;N+=1
  elif t=='B':C|=v;E+=130+J[i];F+=130;N+=1
  elif t=='w':W|=v;E-=100+A[31-i];F-=100;N+=1
  elif t=='W':X|=v;E-=130+J[31-i];F-=130;N+=1
 S=s[1]>'b';Q=int(s[2]);Y=y
def jp(f,s,g,e,o,t,n,m):
 a=False
 for d in e:
  q=T[s][d]
  if q<0 or not(t>>q&1):continue
  l=T[q][d]
  if l<0 or(o>>l&1):continue
  a=True;u=n|1<<q;w=not g and(l>>2)==7-7*S
  if w:m.append((f,l,u,w))
  else:jp(f,l,g,e,o&~(1<<q),t&~(1<<q),u,m)
 if not a and n:m.append((f,s,n,False))
def gn():
 b,k,t,f=(B,C,W|X,(0,1))if S==0 else(W,X,B|C,(2,3))
 u=b|k;o=B|C|W|X;m=[];a=0;z=[0]*4
 for d in(0,1,2,3):
  q=(b if d in f else 0)|k
  s=sh(q,d);z[d]=s;n=s&t
  if n:
   l=sh(n,d)&~o&Z
   if l:a=1
 if a:
  n=u
  while n:
   v=n&-n;q=v.bit_length()-1;n^=v;w=k>>q&1;e=(0,1,2,3)if w else f;jp(q,q,w,e,o&~v,t,0,m)
  return m
 for d in(0,1,2,3):
  s=z[d]
  n=s&~o&Z
  while n:
   v=n&-n;q=v.bit_length()-1;n^=v;g=T[q][3-d];w=b>>g&1;c=w and(q>>2)==7-7*S;m.append((g,q,0,c))
 return m
def mk(f,t,n,a):
 global B,C,W,X,E,F,N,S,Q,Y
 P.append((B,C,W,X,E,F,N,S,Q,Y))
 b=1<<f;c=1<<t;u=1 if S==0 else -1
 if S==0:
  if C&b:C^=b|c;E+=J[t]-J[f]
  elif a:B^=b;C|=c;E+=J[t]-A[f];F+=30
  else:B^=b|c;E+=A[t]-A[f]
 else:
  if X&b:X^=b|c;E-=J[31-t]-J[31-f]
  elif a:W^=b;X|=c;E-=J[31-t]-A[31-f];F-=30
  else:W^=b|c;E-=A[31-t]-A[31-f]
 o=n;h=0
 while o:
  v=o&-o;q=v.bit_length()-1;o^=v;z=q if S else 31-q
  if(C|X)&v:E+=u*J[z];F+=u*130
  else:E+=u*A[z];F+=u*100
  h|=v;N-=1
 if S==0:W&=~h;X&=~h
 else:B&=~h;C&=~h
 Q=0 if n else Q+1;Y+=1;S^=1
def um():
 global B,C,W,X,E,F,N,S,Q,Y
 B,C,W,X,E,F,N,S,Q,Y=P.pop()
def nx(d,a,b,p):
 global nd,ab
 nd+=1
 if lm and nd>=lm:ab=1;return 0
 if Q>=40:return 0
 v=gn()
 if not v:return -M+p
 if Y>=400:return 0
 if d<=0 and v[0][2]==0:u=int(F*(24-N)/96);return 2*len(v)+(E+u if S==0 else-E-u)
 w=None;t=None
 if Y<=380:
  w=(B,C,W,X,S,Q);o=D.get(w)
  if o and o[0]>=d and(o[2]==0 or(o[1]>=b if o[2]==1 else o[1]<=a)):return o[1]
  if o:t=o[3]
 r=L[p]
 def y(m):
  f,u2,n,a2=m
  if(f,u2,n)==t:return 1<<30
  if n:return(1<<28)+n.bit_count()*64+a2
  if a2:return 1<<27
  if(f,u2,n)==r:return 1<<26
  return A[u2 if S==0 else 31-u2]
 v.sort(key=y,reverse=True)
 a0=a;bs=-M;bm=v[0]
 for i,m2 in enumerate(v):
  f,u2,n,a2=m2;mk(f,u2,n,a2)
  if i==0:s=-nx(d-1,-b,-a,p+1)
  else:
   s=-nx(d-1,-a-1,-a,p+1)
   if not ab and a<s<b:s=-nx(d-1,-b,-a,p+1)
  um()
  if ab:return 0
  if s>bs:bs=s;bm=m2
  if s>a:a=s
  if a>=b:
   if n==0 and not a2:L[p]=(f,u2,n)
   break
 if w:D[w]=(d,bs,(bs>=b)+(bs<=a0)*2,bm[:3])
 return bs
def rt():
 global nd,lm,ab
 v=gn()
 if len(v)==1:return v[0]
 nd=0;D.clear();b=v[0]
 for d in range(1,33):
  lm=0 if d==1 else 6000;ab=0;a=-M;c=v[0]
  for m in v:
   f,t,n,a2=m;mk(f,t,n,a2);x=-nx(d-1,-M,-a,1);um()
   if ab:break
   if x>a:a=x;c=m
  if ab:break
  b=c;v.remove(b);v.insert(0,b)
 return b
def nm(q):
 r=q>>2;return chr(97+(q&3)*2+(r&1))+str(r+1)
def ch(g):
 pp(g['position'],g['plies']);l=g['legal_moves']
 f,t,n,a2=rt()
 for m in l:
  if m[:2]!=nm(f)or m[-2:]!=nm(t):continue
  c=0
  if n:
   for i in range(2,len(m),2):
    a=m[i-2:i];b=m[i:i+2];u,v=int(a[1]),int(b[1]);c|=1<<(2*(u+v)-4+((ord(a[0])+ord(b[0]))//2-97-(((u+v)//2-1)&1))//2)
  if c==n:return m
 return l[0]
while 1:
 g=ps('/game')
 if g['status']=='done':break
 while g['status']=='your_move':
  g=ps('/move',{'game':g['game'],'move':ch(g)})
