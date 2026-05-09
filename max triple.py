t=int(input())
while t>0:
    t-=1
    n=int(input())
    a=[int(i) for i in input().split()]
    x=max(a)
    a.remove(x)
    y=max(a)
    a.remove(y)
    z=max(a)
    print(x+y+z)

    