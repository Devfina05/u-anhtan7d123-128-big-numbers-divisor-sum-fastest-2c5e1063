import os,sys
from math import gcd,isqrt
S=(2,3,5,7,11,13,17,19,23,29,31,37,41,43,47)
P=1
for p in S:P*=p
def prime(n):# n>47, coprime to S; first prime bases are exact below 2^62
 d=n-1;s=(d&-d).bit_length()-1;d>>=s
 for a in S:
  x=pow(a,d,n)
  if x==1 or x==n-1:continue
  for _ in range(s-1):
   x=x*x%n
   if x==n-1:break
  else:return False
 return True
def rho(n):# Brent, batch gcd, restart with next constant on failure
 c=1
 while True:
  y=2;r=g=1
  while g==1:
   x=y
   for _ in range(r):y=(y*y+c)%n
   k=0;q=1
   while k<r and g==1:
    z=y
    for _ in range(min(128,r-k)):
     y=(y*y+c)%n;q=q*(x-y)%n
    g=gcd(q,n);k+=128
   r*=2
  if g==n:
   g=1
   while g==1:
    z=(z*z+c)%n;g=gcd(x-z,n)
  if g<n:return g
  c+=1
def sigma(n):
 f={};st=[(n,1)]
 while st:
  m,w=st.pop()
  if gcd(m,P)>1:
   for p in S:
    if m%p==0:
     e=0
     while m%p==0:m//=p;e+=1
     f[p]=f.get(p,0)+e*w
     if m==1:break
   if m==1:continue
  r=isqrt(m)
  if r*r==m:st.append((r,2*w))
  elif prime(m):f[m]=f.get(m,0)+w
  else:
   d=rho(m);st+=[(d,w),(m//d,w)]
 a=1
 for p,e in f.items():a*=(p**(e+1)-1)//(p-1)
 return a
try:
 name=os.listdir('/input')[0]
 data=open('/input/'+name,'rb').read();out='/output/'+name.rsplit('.',1)[0]+'.out'
except Exception:
 data=sys.stdin.buffer.read();out=None
v=list(map(int,data.split()));cache={};ans=[]
for n in v[1:1+v[0]]:
 if n not in cache:cache[n]=sigma(n)
 ans.append(str(cache[n]))
text='\n'.join(ans)+'\n'
if out:open(out,'w').write(text)
else:sys.stdout.write(text)
