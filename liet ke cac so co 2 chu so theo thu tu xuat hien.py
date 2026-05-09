s=input()
x=""
a=[]
dem=0
for i in s:
    x+=i
    dem+=1
    if dem==2:
        a.append(x)
        x=""
        dem=0
map=[]
for i in a:
    if i not in map:
        map.append(i)
map.sort()
for i in map:
    print(i,end=" ")