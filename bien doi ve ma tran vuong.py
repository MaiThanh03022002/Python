n,m=[int(i) for i in input().split()]
a=[]
for i in range(n):
    a.append([int(i) for i in input().split()])
if n>m:
    k=n-m
    dem=0
    for i in range(len(a)):
        if i%2==0:
            for j in range(len(a[i])):
                print(a[i][j],end=" ")
            print()
            dem+=1
        if dem==k:
            break  
    for i in range(2*k+1,len(a)):
        for j in range(len(a[i])):
            print(a[i][j],end=" ")
        print()
elif n<m:
    k=m-n
    dem=0
    for i in range(len(a)):
        if i%2!=0:
            for j in range(len(a[i])):
                print(a[i][j],end=" ")
            print()
            dem+=1
        if dem==k:
            break  
    for i in range(2*k+1,len(a)):
        for j in range(len(a[i])):
            print(a[i][j],end=" ")
        print()    
else :
    for i in range(len(a)):
        for j in range(len(a[i])):
            print(a[i][j],end=" ")
        print()   

