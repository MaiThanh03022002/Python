a=[]
def fibo():
    f1=1
    f2=1
    fn=1
    a.append(1)
    a.append(1)
    for i in range(3,93):
        fn=f2+f1
        f1=f2
        f2=fn
        a.append(fn)

t=int(input())
while t>0:
    t-=1
    fibo()
    n,m=map(int,input().split())
    for i in range(n-1,m):
        print(a[i],end=" ")
    print()