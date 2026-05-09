import math
def snt(x):
    if x<2:
        return 0
    if x==2 :
        return 1
    for i in range(2,int(math.sqrt(x))+1):
        if x%i==0:
            return 0
    return 1
t = int(input())
while t>0:
    t-=1
    a=[int (i) for i in input().split()]
    k=math.gcd(a[0],a[1])
    l=str(k)
    sum=0
    for i in l:
        sum+=int(i)
    if snt(sum)==0:
        print("NO")
    else :
        print("YES")