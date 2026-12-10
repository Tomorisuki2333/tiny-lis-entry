import os
from bisect import*
f=[x for x in os.listdir('/input')if x[-3:]=='.in'][0]
a=list(map(int,open('/input/'+f,'rb').read().split()))
o=[];p=1
for _ in range(a[0]):
 t=[]
 for x in a[p+1:p+1+a[p]]:
  j=bisect_left(t,x)
  if j<len(t):t[j]=x
  else:t+=x,
 p+=a[p]+1;o+=str(len(t)),
os.makedirs('/output',exist_ok=True)
open('/output/'+f[:-3]+'.out','w').write('\n'.join(o)+'\n')
