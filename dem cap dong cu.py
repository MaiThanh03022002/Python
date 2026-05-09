
t=int(input())
a=[]
for i in range(t):
    a.append([str(i) for i in list(input())])
dem=0
for i in a:
    count=0
    for j in i:
        if j=="C":
            count+=1
    dem=dem+count*(count-1)/2      
for i in range(t):
    count=0
    for j in range(t):
        if a[j][i]=="C":
            count+=1
    dem=dem+count*(count-1)/2      
print(int(dem))