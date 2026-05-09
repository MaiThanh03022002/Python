import math
n,m=map(int,input().split())
a=[]
for i in range(1,n+1):
    a.append([int(j) for j in input().split()])
if(n>=m):
    dem=n-m
    for i in range(0,dem*2):
        if(i%2!=0):    
            for j in range(0,m):
                print(a[i][j],end=" ")
            print()
    for i in range(dem*2,n):
        for j in range(0,m):
            print(a[i][j],end=" ")
        print()
else:
    
    for i in range(0,n):   
        dem=m-n
        for j in range(0,m):
            if j%2!=0 and dem>0:
                dem-=1
                continue
            print(a[i][j],end=" ")
        print()