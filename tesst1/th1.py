t=int(input())
while(t>0):
    t-=1
    n=input()
    ok=0
    for i in n:
        if i!='4' and i!='7':
            ok=1
            break
    if ok==0: print("YES")
    else: print("NO")