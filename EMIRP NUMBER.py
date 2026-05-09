import math

def snt(n):
    if(n<2):
        return 0
    for i in range(2,int(math.sqrt(n))+1):
        if(n%i==0):
            return 0
    return 1

t=int(input())
while(t>0):
    t-=1
    n=int(input())
    arr=[]
    dem=0
    for i in range(13,n):
        s=str(i)
        a=list(s)
        a.reverse()
        s="".join(a)
        s=int(s)
        if(s!=i and s<n):
            if snt(i) and snt(s):
                if i not in arr:
                    arr.append(i)
                    arr.append(s)
    for i in arr:
        print(i,end=" ")
    print()