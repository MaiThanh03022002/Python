t= int(input())
while(t>0):
    t-=1
    n=int(input())
    a=[int(i) for i in input().split()]
    k=max(a)
    m=min(a)
    dem=0
    for i in range(m,k+1):
        if i not in a:
            dem+=1
    print(dem)