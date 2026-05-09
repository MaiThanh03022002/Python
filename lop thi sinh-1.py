class TS:
    def __init__(self,name,ns,st1,st2,st3):
        self.name=name
        self.ns=ns
        self.st1=st1
        self.st2=st2
        self.st3=st3
    def tb(self):
        k=self.st1+self.st2+self.st3
        return k
a=TS(input(),input(),float(input()),float(input()),float(input()))
t="{:.1f}".format(a.tb())
print(a.name,a.ns,t)
