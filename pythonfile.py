
s=input()
count =1
dem=0
d=0
s=s.lower()

for i in s:
    if i>="a" and i<="z":
        dem+=1
    if i==".":
        dem+=1
        d+=1
    if i=="_":
        dem+=1

n=len(s)

if dem!=n:
    count=0
if d!=1:
    count=0 
if s[n-3:]!=".py" :
    count=0
if count:
    print("yes")
else:
    print("no")

