
import math


def snt(n):
    if n<2:
        return 0
    if n==2:
        return 1
    for i in range(3,int(math.sqrt(n))+1):
        if n%i==0:
            return 0
    return 1


t=int(input())
while t>0:
    t-=1
    n=input()
    s=""
    for i in range(len(n)-4,len(n)):
        s+=n[i]
    s=int(s)
    if snt(s)==1:
        print("YES")
    else:
        print("NO")
