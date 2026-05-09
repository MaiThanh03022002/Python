t=int(input())
while(t>0):
    t-=1
    n=int(input())
    a=[int(i) for i in input().split()]
    m={}
    for i in a:
        if i in m:
            m[i]+=1
        else:
            m[i]=1
    for i in m:
        if m[i]%2!=0:
            print(i)