import math
class PS:
    def __init__(self,st1,st2):
        self.st1=st1
        self.st2=st2
    def output(self):
        k=math.gcd(self.st1,self.st2)
        self.st1=int(self.st1/k)
        self.st2=int(self.st2/k)
a=[int(i) for i in input().split()]
b=PS(a[0],a[1])
b.output()
print(str(b.st1)+"/"+str(b.st2))