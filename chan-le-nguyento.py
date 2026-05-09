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
    sum=0
    ok=1
    for i in range(len(n)):
        sum+=int(n[i])
        if i%2==0 and int(n[i])%2!=0:
            ok=0
            break
        if i%2!=0 and int(n[i])%2==0:
            ok=0
            break
    if snt(sum)==0:
        ok=0
    if ok:
        print("YES")
    else :
        print("NO")