
t=int(input())
while t>0:
    t-=1
    n=input()
    dem=False
    for i in range(2,len(n),1):
        if n[i]!=(n[i-2]):
            dem=True
            break
    if dem:
        print("NO")
    else:
        print("YES")