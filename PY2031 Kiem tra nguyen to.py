import math
def snt(x):
    if x<2:
        return 0
    for i in range(2,int(math.sqrt(x))+1):
        if  x%i==0:
            return 0
    return 1
n,m=[int(i) for i in input().split()]
a=[]
for i in range(n):
    b=[int(i) for i in input().split()]
    c=[]
    for k in b:
        if snt(k):
            c.append(1)
        else:
            c.append(0)
    a.append(c)
for i in a:
    for j in i:
        print(j,end=" ")
    print()