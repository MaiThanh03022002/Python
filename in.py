s1 = input()
s2 = input()
s3 = {}
s4 = {}
for i in s1:
    s3.add(i)
for i in s2:
    s4.add(i)
k = s3.intersection(s4)
print(k)
