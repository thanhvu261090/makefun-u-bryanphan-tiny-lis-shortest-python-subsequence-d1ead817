import os,bisect as b
f=os.listdir('/input')[0]
v=map(int,open('/input/'+f).read().split())
s=''
for _ in[0]*next(v):
 l=[]
 for _ in[0]*next(v):
  j=b.bisect_left(l,x:=next(v));l[j:j+1]=[x]
 s+=f'{len(l)}\n'
open('/output/'+f[:-3]+'.out','w').write(s)
print(s)
