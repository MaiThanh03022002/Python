t=int(input())
while t>0:
    t-=1
    n=input()
    count=0
    for i in n:
        if i<"0" or i>"2":
            count=1
            break
    if count==0:
        print("YES")
    else :
        print("NO")