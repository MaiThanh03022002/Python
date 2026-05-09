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
    dem=0
    if snt(len(n))==0:
        ok=0
    for i in n:
        if snt(int(i)):
            dem+=1
    if dem<=(len(n)-dem):
        ok=0
    if ok:
        print("YES")
    else :
        print("NO")