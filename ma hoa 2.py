while True:
    n=input()
    if(n=="0"):
        break
    t,s=[ str(i) for i in n.split()]
    t=int(t)
    p="ABCDEFGHIJKLMNOPQRSTUVWXYZ_."
    s1=""
    for i in s:
        x=0
        for j in p:
            if i==j:
                break
            x+=1
        x=(x+t)%28
        s1=p[x]+s1
    print(s1)