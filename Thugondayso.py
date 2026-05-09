n=int(input())

a=[int(i) for i in input().split()]
k=1
while k:
    k=0
    i=0
    while i<len(a)-1:
        if (a[i]+a[i+1])%2==0:
            del a[i]
            del a[i]
            k=1
        i+=1
print(len(a))