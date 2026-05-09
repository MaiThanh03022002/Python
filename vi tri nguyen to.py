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
t=int(input())
while t>0:
    t-=1
    n=input()
    check=True
    for i in range(len(n)):
        if snt(i)==1 and snt(int(n[i]))==0:
            check=False
        if snt(i)==0 and snt(int(n[i]))==1:
            check=False
    if check:
        print("YES")
    else:
        print("NO")