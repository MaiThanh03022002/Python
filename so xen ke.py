t=int(input())
while t>0:
    t-=1
    n=input()
    ok=1
    if len(n)%2==0:
        ok=0
    if n[0]==n[1]:
        ok=0
    for i in range(2,len(n),2):
        if n[i]!=n[i-2]:
            ok=0
            break
    if ok:
        print("YES")
    else:
        print("NO")