import math
t=int(input())
while t>0:
    t-=1
    n=int(input())
    s=str(n)
    s=list(s)
    s.reverse()
    s=''.join(s)  
    s=int(s)
    if math.gcd(n,s)==1:
        print("YES")
    else :
        print("NO")
