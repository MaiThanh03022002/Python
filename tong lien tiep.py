import math
t=int(input())
while t>0:
    t-=1
    n=int(input())
    l=1
    dem=0
    while(l*(l+1)<2*n):
        a=(n-l*(l+1)/2)/(l+1)
        if a==int(a):
            dem+=1
        l+=1
    print(dem)