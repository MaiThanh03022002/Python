
def check(a):
    return a[0] == a[1] and a[1] == a[2] and a[2] == a[3]


while True:
    a=[int(i) for i in input().split()]
    dem=0
    if a[0]==0 and check(a):
        break
    while check(a)==False: 
        
        tmp=a[0]
        a[0]=abs(a[0]-a[1])
        a[1]=abs(a[1]-a[2])
        a[2]=abs(a[2]-a[3])
        a[3]=abs(a[3]-tmp) 
        dem+=1
    print(dem)    



