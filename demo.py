class student:
    #class variable
    school_name="ptit"
    def __init__(self,name,code):
        #instance variable
        self.code=code
        self.name=name
    def show(self):
        print(f"Code:{self.code}, Name:{self.name}")
student.__init__
print(student)

    