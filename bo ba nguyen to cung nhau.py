import math
a=[int (i) for i in input().split()]
for i in range(a[0],a[1]-1):
    for j in range(i,a[1]):
        if math.gcd(i,j)==1:
            for l in range(j,a[1]+1):
                if math.gcd(j,l)==1 and math.gcd(i,l)==1:
                    print("("+str(i)+", "+str(j)+", "+str(l)+")")