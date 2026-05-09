t=int(input())
while t>0:
    t-=1
    n=input()
    m=list(n)
    m.reverse()
    m="".join(m)
    check=0
    for i in range(1,len(n)):
        if abs(ord(n[i])-ord(n[i-1]))!=abs(ord(m[i])-ord(m[i-1])):
            check=1
            break
    if check:
        print("NO")
    else:
        print("YES")
