class Rectangle:
    def __init__(self,dai,rong,mau):
        self.dai=dai
        self.rong=rong
        self.mau=mau
    def ok(self) :
        if self.dai <= 0 or self.rong <=0 : return 0
        return 1
    def perimeter(self):
        return (self.dai+self.rong)*2
    def area(self):
        return self.dai*self.rong   
arr = input().split()
r = Rectangle(int(arr[0]), int(arr[1]), arr[2])
if(r.ok()==1):
    print(r.perimeter(), r.area(), r.mau.title())
else: print('INVALID')
