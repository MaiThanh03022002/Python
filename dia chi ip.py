t=int(input())
while(t>0):
    t-=1
    a=input().split(".")
    dem=0
    if len(a)<4:
        dem=1
    for i in a:
        if i.isdigit():
            if int(i)<0 or int(i)>255:
                dem=1
                break
        else:
            dem=1
    if(dem==0):
        print("YES")
    else:
        print("NO")