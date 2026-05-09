
n=input()
x=""
a=[]
dem=0
for i in n:
    x+=i
    dem+=1
    if dem==2:
        if x not in a:
            a.append(x)
        x=""
        dem=0
a.sort()
for i in a:
    print(i,end=" ")
