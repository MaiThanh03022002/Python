t=int(input())
while(t>0):
    t-=1
    a,b=map(int,input().split())
    n=[int(i) for i in input().split()]
    m= max(n)
    for i in range(a):
        if n[i]==m:
            n.insert(i,b)
            break
    x=[]
    y=[]
    for i in n:
        if i<0:
            x.append(i)
        else:
            y.append(i)
    for i in x:
        print(i,end=" ")
    for i in y:
        print(i,end=" ")
    print()