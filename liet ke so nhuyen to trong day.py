import math


def snt(n):
    if n<2:
        return 0
    for i in range(2,int(math.sqrt(n))+1):
        if n%i==0:
            return 0
    return 1


n=int(input())
a=[int(i) for i in input().split()]
f={}
for i in a:
    if i in f:
        f[i]+=1
    else:
        f[i]=1
for i in a:
    if snt(i) and f[i]>0:
        print(i,f[i])
        f[i]=0
        
            
                
    
