t=int(input())
while t>0:
    t-=1
    n=int(input())
    a=[int(i) for i in input().split()]
    dem=0
    a.sort()
    i=0
    while i<len(a)-2:
        l=i+1
        r=len(a)-1
        while l<r:
            if a[i]+a[l]+a[r]==0:
                dem+=1
                l+=1
            elif a[i]+a[l]+a[r]<0:
                l+=1
            else:
                r-=1
        i+=1
    print(dem)
