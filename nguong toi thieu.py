s=input()
k=int(input())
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
map={}
for i in a:
    if i  not in map:
        map[i]=1
    else:
        map[i]+=1
ok=0
for i in sorted(list(map)):
    if(map[i]>=k):
        print(i,map[i])
        ok=1
if ok==0:
    print("NOT FOUND")