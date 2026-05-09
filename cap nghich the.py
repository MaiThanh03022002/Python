t=int(input())
a=[int(i) for i in input().split()]
dem=0
for i in range(t-1):
    k=a[i]
    for j in range(i+1,t):
        if k>a[j]:
            dem+=1
print(dem)            