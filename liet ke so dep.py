def ngon(k):
    v=str(k)
    for i in v:
        if (int)(i)%2!=0:
            return 0
    a=list(v)
    a.reverse()
    v1="".join(a)
    du=len(v)%2
    if v1==v and du==0:
        return 1
    else :
        return 0
t=int(input())
while t>0:
    n=int(input())
    for i in range(22,n,22):
        if ngon(i):
            print(i,end=" ")
    print()
    t-=1

