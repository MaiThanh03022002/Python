import math
def snt(n):
    if n<2:
        return 0
    if n==2 :
        return 1
    for i in range(2,int(math.sqrt(n))+1):
        if n%i==0:
            return 0
    return 1


t=int(input())
while t>0:
    t-=1
    ok=1
    dem=0
    n=input()
    for i in range(len(n)):
        if snt(int(n[i]))==1:
            dem+=1

    if dem <(len(n)-dem) or snt(len(n))==0:
        ok=0
    if ok==1:
        print("YES")
    else:
        print("NO")
