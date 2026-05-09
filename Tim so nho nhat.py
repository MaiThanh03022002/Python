t=int(input())
while t>0:
    a=[]
    s=input()
    i=0
    s1=""
    while i<=(len(s)-1):
        if len(s1)==0 and s[i]=='0':
            a.append(s[i])
            i+=1
            continue
        if s[i]>='0' and s[i]<='9':
            s1+=s[i]
        
        else:
            if len(s1)!=0:
             
                a.append((int)(s1))
                s1=""
        if i==(len(s)-1) and len(s1)!=0:
         
            a.append((int)(s1))
        i+=1
    print(min(a))
    t-=1