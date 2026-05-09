t=int(input())
while t>0:
    t-=1
    n=input()
    m=input()
    i=0
    dem=0
    while i<len(n)-len(m)+1:
        if n[i]==m[0]:
            ok=1
            for j in range(i,len(m)+i):
                if n[j]!=m[j-i]:
                    ok=0
            if ok:
                dem+=1
                i+=(len(m)-1)
        i+=1
    print(dem)
            