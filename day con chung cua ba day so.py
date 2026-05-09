t=int(input())
while(t>0):
    t-=1
    n,m,k=[int(i) for i in input().split()]
    a=[int(i) for i in input().split()]
    b=[int(i) for i in input().split()]
    c=[int(i) for i in input().split()]
    mapa={}
    mapb={}
    mapc={}
    map={}
    for i in a:
        if i not in mapa:
            mapa[i]=1
        else:
            mapa[i]+=1
    for i in b:
        if i not in mapb:
            mapb[i]=1
        else:
            mapb[i]+=1
    for i in c:
        if i not in mapc:
            mapc[i]=1
        else:
            mapc[i]+=1
    for i in mapa:
        if i in mapb and i in mapc:
            map[i]=min(mapa[i],mapb[i],mapc[i])
    if len(map)==0:
        print("NO")
    else:
        for i in map:
            for j in range(map[i]):
                print(i,end=" ")
        print()
    