t=int(input())
while t>0:
    t-=1
    n=int(input())
    s=input()
    if n==2:
        print(s)
        continue
    elif n==4:
        k=2
    elif n==8:
        k=3
    else:
        k=4
    s1=""
    l=len(s)-1
    i=0
    sum=0
    dem=0
    while l>=0:
        if s[l]=="0":
            dem+=1
            i+=1
        if s[l]=="1":
            sum+=pow(2,i)
            dem+=1
            i+=1
        if dem==k:
            if sum>=10:
                s1=s1+chr(sum+55)
            else:
                s1=s1+str(sum)
            sum=0
            dem=0
            i=0
        l-=1
    if sum>0:
        s1+=str(sum)
    s2=list(s1)
    s2.reverse()
    
    s1="".join(s2)
    print(s1)