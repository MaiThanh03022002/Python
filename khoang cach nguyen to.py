import math
from re import A

a=[]
def snt(n):
    if n<2:
        return 0
    for i in range(2,int(math.sqrt(n))+1):
        if n%i==0:
            return 0
    return 1


def lk(n):
    i=2
    while True:
        if snt(i):
            a.append(i)
        i+=1
        if len(a)==n:
            break

n,m=map(int,input().split())
lk(n)
print(m,end=" ")
for i in a:
    m=m+i
    print(m,end=" ")



