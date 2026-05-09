t=int(input())
a=[int(i) for i in input().split()]
dem=0
for i in range(1,t):
    if a[i]!=a[i-1]:
        dem+=1
print(dem)