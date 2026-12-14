import os,sys
sys.setrecursionlimit(10000)
p=os.listdir('/input')[0]
d=list(map(int,open('/input/'+p,'rb').read().split()))
out=[];i=1
for _ in range(d[0]):
 n,m=d[i],d[i+1];i+=2
 adj=[0]*n
 for _ in range(m):
  u,v=d[i],d[i+1];i+=2
  adj[u]|=1<<v;adj[v]|=1<<u
 closed=[adj[v]|(1<<v) for v in range(n)]
 # greedy independent set (min degree first) = incumbent lower bound
 S=(1<<n)-1;best=[0]
 while S:
  v=min((v for v in range(n) if S>>v&1),key=lambda v:(adj[v]&S).bit_count())
  best[0]+=1;S&=~closed[v]
 def mis(S,c):
  while S:
   # degrees within S; take a vertex of degree <=1, else branch on max degree
   bestv=-1;bd=-1;low=-1
   x=S
   while x:
    b=x&-x;v=b.bit_length()-1;x^=b
    deg=(adj[v]&S).bit_count()
    if deg<=1:low=v;break
    if deg>bd:bd=deg;bestv=v
   if low>=0:
    c+=1;S&=~closed[low];continue
   break
  if not S:
   if c>best[0]:best[0]=c
   return
  # upper bound: greedy clique cover of S (each clique adds <=1 to an IS)
  cnt=0;T=S
  while T:
   cnt+=1;cand=T
   while cand:
    b=cand&-cand;T&=~b;cand&=adj[b.bit_length()-1]&T
  if c+cnt<=best[0]:return
  v=bestv
  mis(S&~closed[v],c+1);mis(S&~(1<<v),c)
 mis((1<<n)-1,0)
 # answer = n - size of maximum independent set
 out.append(str(n-best[0]))
open('/output/'+p[:-3]+'.out','w').write('\n'.join(out)+'\n')
