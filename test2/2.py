import math
def snt(k):
    if k<2:
        return 0
    for i in range(2,int(math.sqrt(k))+1):
        if k%i==0:
            return 0
    return 1
    
t=int(input())
while(t>0):
    t-=1
    n=input()
    sum=0
    for i in n:
        sum+=int(i)
    if(snt(sum)==0):
        print("NO")
    else:
        print("YES")