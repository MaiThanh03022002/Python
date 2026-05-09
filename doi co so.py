t=int(input())
while t>0:
    t-=1
    a=[int(i) for i in input().split()]
    lst=[]
    while a[0]>=1:
        k=a[0]%a[1]
        lst.append(k)
        a[0] =int(a[0]/a[1])
    lst.reverse()
    s=""
    for i in lst:
        if i>=10:
            s=s+chr(i+55)
        else:
            s=s+str(i)
    print(s)