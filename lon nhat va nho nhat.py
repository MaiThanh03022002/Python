while(True):
    n=int(input())
    if n==0:
        break
    i=int(input())
    Max=i
    Min=i
    while(n-1>0):
        n-=1
        j=int(input())
        Min=min(Min,j)
        Max= max(Max,j)
    if(Min==Max):
        print("BANG NHAU")
    else:
        print(Min,Max)    