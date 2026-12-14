from bisect import*
from glob import*
p=glob('/input/*')[0];d=map(int,open(p).read().split());w=open(f'/output/{p[7:-3]}.out','w')
for _ in' '*next(d):
 t=[];n=next(d)
 while n:n-=1;j=bisect_left(t,x:=next(d));t[j:j+1]=x,
 print(len(t),file=w)