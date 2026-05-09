def giaithua (x):
    count=1
    
    if x==0 or x==1:
        return count
    for i in range(2,x+1):
        count *=i
    return count
t=int(input())
while t>0:
    t-=1
    n=input()
    ds=list(n)
    sum=0
    for i in range(len(ds)):
        sum+=giaithua(int(ds[i]))
    if sum==int(n):
        print("Yes")
    else :
        print("No")

