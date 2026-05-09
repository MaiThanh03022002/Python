from operator import truediv


t=int(input())
while t>0:
    t-=1
    n=input()
    if len(n)<3:
        print("NO")
        continue
    m=0
    vt=0
    for i in range(len(n)):
       if m<int(n[i]):
        m=int(n[i])
        vt=i
    dem=True
    for i in range(1,vt+1):
        if n[i]<=n[i-1]:
            dem=False
            break
    for i in range(vt+1,len(n)):
        if n[i]>=n[i-1]:
            dem=False
            break
    if dem:
        print("YES")
    else:
        print("NO")
    