a=[i.lower() for i in input().split(" ")]
b=[i.lower() for i in input().split(" ")]
map={}
mapa={}
mapb={}
for i in a:
    map[i]=1
    mapa[i]=1
for i in b:
    map[i]=1
    mapb[i]=1
for i in sorted(list(map)):
    print(i,end=" ")
print()
for i in sorted(list(mapa)):
    if i in mapb:
        print(i,end=" ")