t=int(input())
while t>0:
    t-=1
    n=input()
    sumchan=0
    sumle=0
    tich=1
    for i in range(len(n)):
        if i%2!=0:
            sumchan+=int(n[i])
        else:
            sumle+=int(n[i])
            if int(n[i])!=0:
                tich=tich*int(n[i])
    if sumle==0:
        tich=0
    print(tich,sumchan)

