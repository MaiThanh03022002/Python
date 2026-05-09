s=input()
s1=""
a=[]
dem=0
for i in s:
    s1=s1+i
    dem+=1
    if dem==2:
        a.append(s1)
        s1=""
        dem=0
m={}
for i in a:
    if i in m:
        m[i]+=1
    else:
        m[i]=1
for i in a:
    if m[i]>0:
        print(i,m[i])
        m[i]=0