import math

class PS:
    def __init__(self, x, y):
        self.x = x
        self.y = y
    def sum(self, x) :
        a = self.y * x.x + x.y * self.x
        b = self.y * x.y
        self.x = a
        self.y = b    
    def rutgon(self) :
        k = math.gcd(self.x, self.y)
        self.x = int(self.x / k)
        self.y = int(self.y / k)
a = [int(x) for x in input().split()]
x = PS(a[0], a[1])
y = PS(a[2], a[3])
x.sum(y)
x.rutgon()
print(str(x.x)+"/"+str(x.y))