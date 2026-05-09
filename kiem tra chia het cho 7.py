t=int(input())
while t>0:
    t-=1
    n=int(input())
    sum=n
    if sum%7==0:
        print(sum)
        continue
    dem=0
    for i in range(1000):
        m=str(sum)
        a=list(m)
        a.reverse()
        m="".join(a)
        m=int(m)
        sum+=m
        if sum%7==0:
            print(sum)
            dem=1
            break
    if dem==0:
        print(-1)


