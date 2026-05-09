import math
def snt(x):
    if x<2:
        return 0
    if x==2:
        return 1        
    for i in range(2,int(math.sqrt(x))+1):
        if x%i==0:
            return 0
    return 1
t=int(input())
while t>0:
    t-=1
    n=input()
    sum=0
    for i in n:
        sum+=int(i)
    if snt(sum)==1:
        print("YES")
    else:
        print("NO")