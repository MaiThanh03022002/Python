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
    count =0
    if snt(int(n))==0:
        count=1
    ds=list(n)
    sum=0
    for i in range(len(ds)):
        sum+=int(ds[i])
        if snt(int(ds[i]))==0:
            count=1
            break
    if snt(sum)==0:
        count=1    
    ds.reverse()
    n1="".join(ds)
    if snt(int(n1))==0:
        count=1
    if count==0:
        print("Yes")
    else :
        print("No")
