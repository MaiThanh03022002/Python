import math
def  snt(n):
    if(n<2):
        return 0
    for i in range(2,int(math.sqrt(n))+1):
        if n%i==0:
            return 0
    return 1
t=int(input())
while(t>0):
    t-=1
    n=int(input())
    dem=0
    for i in range(2,n):
        if (i+6)>=n:
            break
        if snt(i) and snt(i+2) and snt(i+6) or snt(i) and snt(i+4) and snt(i+6):
                dem+=1
    print(dem)
