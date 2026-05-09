import math


def snt(n):
    if n<2:
        return 0
    for i in range(2,int(math.sqrt(n))+1):
        if n%i==0:
            return 0
    return 1


t=int(input())
while t>0:
    t-=1
    n=input()
    ok=1
    s=""
    for i in range(len(n)-4,len(n)):
        s+=n[i]
    s=int(s)
    if snt(s)==0:
        ok=0
    if ok:
        print("YES")
    else :
        print("NO")