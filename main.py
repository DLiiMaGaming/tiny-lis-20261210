import os,bisect
n=os.listdir('/input')[0]
s=map(int,open('/input/'+n).read().split())
f=open('/output/'+n[:-3]+'.out','w')
for n in range(next(s)):
 d=[]
 for n in range(next(s)):
  x=next(s);k=bisect.bisect_left(d,x);d[k:k+1]=x,
 print(len(d),file=f)