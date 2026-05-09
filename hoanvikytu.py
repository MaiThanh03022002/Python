import itertools
s=input()
n=len(s)
a=list(s)
hv=itertools.permutations(a)
for i in hv:
    for j in i:
        print(j,end="")
    print()

