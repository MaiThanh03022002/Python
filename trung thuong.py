
t=int(input())
while t>0:
    t-=1
    n=int(input())
    a=[]
    for i in range(n):
        k=int(input())
        a.append(k)
    a.sort()
    maxi=0
    vt=0
    for i in range(n):
        if maxi<a.count(a[i]):
            maxi=a.count(a[i])
            vt=a[i]
    print(vt)
    
    
    