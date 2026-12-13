import os
from collections import deque
I=os.environ.get('MAKEFUN_INPUT_DIR','/input');O=os.environ.get('MAKEFUN_OUTPUT_DIR','/output')
f=sorted(x for x in os.listdir(I) if x.endswith('.in'))[0]
a=open(os.path.join(I,f)).read().split('\n')
t=int(a[0]);p=1;o=[]
for _ in range(t):
 R,C=map(int,a[p].split());p+=1;g=''.join(a[p:p+R]);p+=R
 s=g.index('S');e=g.index('E');v={s:0};q=deque([s])
 while q:
  x=q.popleft()
  if x==e:break
  for y in (x-1,x+1,x-C,x+C):
   if 0<=y<len(g) and g[y]!='#' and y not in v and abs(y//C-x//C)+abs(y%C-x%C)==1:
    v[y]=v[x]+1;q.append(y)
 o.append(str(v.get(e,-1)))
os.makedirs(O,exist_ok=True)
open(os.path.join(O,f[:-3]+'.out'),'w').write('\n'.join(o)+'\n')
