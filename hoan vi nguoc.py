import itertools

t=int(input())
while(t>0):
    t-=1
    n=int(input())
    a=[]
    for i in range(1,n+1):
        a.append(i)
    b=[]
    x=''
    for i in itertools.permutations(a):
        for j in i:
            x=x+str(j)
        b.append(x)
        x=""
    b.reverse()
    print(len(b))
    for i in b:
        print(i,end=" ")
    print()
