
t=int(input())
while t>0:
    t-=1
    n=int(input())
    a=[int(i) for i in input().split()]
    ok=0
    for i in a:
        dem=a.count(i)
        if dem>(int(n/2)):
            print(i)
            ok=1
            break
    if ok==0:
        print("NO")