
m,n=[int(i) for i in input().split()]
a=[int(i) for i in input().split()]
map={}
for i in a:
    if i in map:
        map[i]+=1
    else:
        map[i]=1
Max=0
for i in map:
    Max=max(Max,map[i])
max2=0
for i in map:
    if map[i]<Max and map[i]>max2:
        max2=map[i]
if max2==0:
    print("NONE")
else:
    for i in sorted(list(map)):
        if map[i]==max2:
            print(i)
            break
