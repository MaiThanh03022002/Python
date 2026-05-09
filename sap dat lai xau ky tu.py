t=int(input())
i=1
while t>0:
    t-=1
    n=input()
    m=input()
    ls1=list(n)
    ls2=list(m)
    ls1.sort()
    ls2.sort()
    n="".join(ls1)
    m="".join(ls2)
    
    print("Test "+str(i)+": ",end="")
    i+=1
    if n==m:
        print("YES")
    else:
        print("NO")