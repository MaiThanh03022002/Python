t=int(input())
while t>0:
    a=[float(i) for i in input().split()]
    
    dem=0
    while a[0]<a[2]:
        a[0]=a[0]+(a[0]/100*a[1])
        dem+=1
    print(dem)
    t-=1