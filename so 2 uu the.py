
t=int(input())
while t>0:
    t-=1
    n=int(input())
    dem =0
    for i in range(2,pow(10,6)):
        k=str(i)
        dem2=0
        if dem==n:
            break
        for j in k:
            if j!="0" or j!="1"or j!="2":
                break
            if j=="2":
                dem2+=1
        if dem2>len(k):
            print(k)
            dem+=1



