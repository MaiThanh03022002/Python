import math
def dao(n):
    m=list(str(n))
    m.reverse()
    v="".join(m)
    return int(v)
t=int(input())
while(t>0):
    t-=1
    k=int(input())
    l=dao(k)
    if math.gcd(k,l)==1:
        print("YES")
    else:print("NO")