from math import sqrt


t=int(input())

while t>0:
    
    n=int(input())

    s="1"
    dem=0
    while n%2==0:
        n=n/2
        dem+=1
    if dem>0:
        s=s+" * 2^"+str(dem)
        dem=0
    for i in range(3,int(sqrt(n))+1,2):
        while n%i==0:
            n=n/i
            dem+=1
        if dem>0:
            s=s+" * " +str(i)+"^"+str(dem)
            dem=0
    if n>1:
        s=s+" * " +str(int(n))+"^1"
    print(s)
    t-=1

