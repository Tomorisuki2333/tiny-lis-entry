import os
from bisect import*
g=os.environ.get
i=g('MAKEFUN_INPUT_DIR','/input')
f=[x for x in os.listdir(i)if x[-3:]=='.in'][0]
a=list(map(int,open(i+'/'+f,'rb').read().split()))
o=[];p=1
for _ in range(a[0]):
 t=[]
 for x in a[p+1:p+1+a[p]]:
  j=bisect_left(t,x)
  if j<len(t):t[j]=x
  else:t+=x,
 p+=a[p]+1;o+=str(len(t)),
d=g('MAKEFUN_OUTPUT_DIR','/output')
os.makedirs(d,exist_ok=True)
open(d+'/'+f[:-3]+'.out','w').write('\n'.join(o)+'\n')
