n,m=[int(i) for i in input().split()]
a=[[]]*n
Max, Min, ok, l = 0, 10**6, 0, 0
for i in range(n) : 
    a[i] = [int(x) for x in input().split()]
    Max = max(Max, max(a[i]))
    Min = min(Min, min(a[i]))
for i in range(len(a)):
    for j in range(len(a[i])):
        if a[i][j]==Max-Min:
            if(ok==0):
                print(Max-Min)
                ok=1
                l=1
            print('Vi tri [', i, '][', j, ']', sep = '')
if(l==0):
    print("NOT FOUND")
