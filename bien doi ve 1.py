while True:
    n=int(input())
    if n==0:
        break
    if n==1:
        print(1)
        continue
    dem=1
    while n!=1:
        if n%2==0:
            n=n/2
            dem+=1
        else:
            n=n*3+1
            dem+=1
    print(dem)