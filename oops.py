class Rectangle:
    def __init__(self,length,height):
        self.length=length
        self.height=height
    def area(self):
        return self.length*self.height
    def perimeter(self):
        return self.length*2+self.height*2
r1=Rectangle(25,17)
print(r1.area())
print(r1.perimeter())


