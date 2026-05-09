from math import gcd


n=int(input())
a=[int(i) for i in input().split()]
a.sort()
b=[]
for i in range(0,n-1):
    for j in range(i+1,n):
        if gcd(a[i],a[j])==1:
            s=str(a[i])+" "+str(a[j])
            b.append(s)
for i in b:
    print(i)