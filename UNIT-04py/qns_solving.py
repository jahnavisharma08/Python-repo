# class Greeter :
#     def say_hello(self):
#         print("hello from the greeter")
# Greeter().say_hello()




# wrong
# class counter:
#     def set_value(self,n):
#         self.value=n
#         return self.value
#     def show(self):
#         return self.show()
# value1=counter()
# v2=value1.set_value(2346)
# print(v2)
# v3=value1.show()
# print(v3)
 

# class rectangle:
#     def __init__(self,length,width):
#         self.length=length
#         self.width=width
#     def area(self):
#         return self.length* self.width
#     def perimeter(self):
#         return 2*(self.length+self.width)
# value=rectangle(2,3)
# print(value.area())
# print(value.perimeter())

# class Cons:
#     def __init__(self):
#         print("object created")
# obj1=Cons()
# print(obj1)
# obj2=Cons()
# print(obj2)
# obj3=Cons()
# print(obj3)

# class circle:
#     def __init__(self,radius):
#         self.radius=radius
#     def area(self):
#         return 3.14*self.radius
# val1=circle(2)
# print(val1.area())

# class person:
#     def __init__(self,age=0):
#         if age<0:
#             print("invalid age ")
#             self.age=None
#         else:
#             self.age=age
#             return age 
#     def __str__(self):
#        return f"person age :{self.age}"
# obj=person(-23)
# print(obj)


class student:
    def __init__(self,m1,m2,m3):
        self.m1=m1
        self.m2=m2
        self.m3=m3
    def total(self):
        return self.m1+self.m2+self.m3
    def average(self):
        return (self.m1+self.m2+self.m3)//2
val=student(2,3,4)
print(val.total())
print(val.average())
    