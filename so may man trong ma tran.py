n,m=map(int,input().split())
a=[[]*m]*n
for i in range(n):
    a[i]=[int(i) for i in input().split()]
Max=0
Min=10000
for i in range(n):
    Max=max(Max,max(a[i]))
    Min=min(Min,min(a[i]))
ok=0

for i in range(n):
    for j in range(m):
        if(Max-Min==a[i][j]):
            if ok==0:
                print(a[i][j])
                ok=1
            print("Vi tri ["+str(i)+"] ["+str(j)+"]")
if(ok==0):
    print("NOT FOUND")