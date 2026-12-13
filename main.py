import os
I=os.environ.get('MAKEFUN_INPUT_DIR','/input');O=os.environ.get('MAKEFUN_OUTPUT_DIR','/output')
f=[x for x in os.listdir(I)if'.in'in x][0]
a=open(os.path.join(I,f)).read().split()
t=int(a[0]);p=1;o=[]
for _ in range(t):
 R,C=map(int,a[p:p+2]);p+=2;g=''.join(a[p:p+R]);p+=R
 s=g.index('S');e=g.index('E');v={s:0};q=[s];i=0
 while i<len(q):
  x=q[i];i+=1
  if x==e:break
  for y in(x-1,x+1,x-C,x+C):
   if 0<=y<len(g) and g[y]!='#' and y not in v and(y//C==x//C or y%C==x%C):v[y]=v[x]+1;q.append(y)
 o.append(str(v.get(e,-1)))
os.makedirs(O,exist_ok=True)
open(os.path.join(O,f[:-3]+'.out'),'w').write('\n'.join(o)+'\n')
