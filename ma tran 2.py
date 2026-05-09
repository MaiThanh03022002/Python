import math
n= int(input())
a=[]
for j in range(n):
    a.append([int(i) for i in input().split()])

k=int(input())
sumt=0
sumd=0
for i in range(n-1):
    for j in range(n-i-1):
        sumt+=a[i][j]
for i in range(1,n):
    for j in range(n-i,n):
        sumd+=a[i][j]
if k>=abs(sumd-sumt):
    print("YES")
    
else:
    print("NO")

print(abs(sumd-sumt))