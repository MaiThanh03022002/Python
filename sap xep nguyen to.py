import math
import functools
def snt(x):
    if x<2: return 0
    for i in range(2,int(math.sqrt(x))+1):
        if x%i==0:
            return 0
    return 1
t=int(input())
a=[int(i) for i in input().split()]
b=[]
for i in a:
    if snt(i)==1:
        b.append(i)
b.sort()
k=0
for i in a:
    if snt(i)==1:
        print(b[k],end=" ")
        k+=1
    else:
        print(i,end=" ")