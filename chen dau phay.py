n=input()
l=list(n)
s=""
dem=0
for i in range(len(n)-1,-1,-1):
    dem+=1
    s=s+l[i]
    if dem==3 and i!=0:
        s=s+","
        dem=0
s=list(s)
s.reverse()
s=''.join(s)        
print(s)