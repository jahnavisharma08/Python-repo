# class student:
#     college="rungta"
#     count=0
#     def __init__(self):
#         student.count+=1
# obj1=student()
# #print(obj1.college)
# obj2=student()
# obj3=student()
# obj4=student()
# print(student.count)
# # print(obj2.college)
# # print("college is ", student.college)
# student.college="RISU"
# print(student.college)
# print(obj4.college)

# class Student:
#     college = "Rungta"

# s1 = Student()
# s2 = Student()
# s1.college = "XYZ"
# print(s1.college, s2.college, Student.college)

# class Team:
#     def __init__(self):

#         self.members = []
#     def add(self, name):
#         self.members.append(name)

# t1 = Team()
# t2 = Team()
# t1.add("Ravi")
# t2.add("Priya")
# print(t1.members, t2.members)


# class saving:
#     rate=5
#     def __init__(self,balance):
#         self.balance=balance
#     def save(self):
#         return self.balance*self.rate/100
# obj1=saving(100)
# print(obj1.save())

# class dict:
#     college="rungta"
#     def __init__(self,name,age,course):
#         self.name=name
#         self.age=age
#         self.course=course
        
# obj=dict("jahnvi",18,"btech")
# print(obj.__dict__)
# print(dict.__dict__)



# class get_set:
#     def __init__(self,name,roll):
#         self.name=name
#         self.__roll=roll
#     def get_roll(self):
#         return self.__roll
# class student(get_set):
#     def __init__(self,name,roll,course):
#         super().__init__(name,roll)
#         self.course=course
# stu=student("jahvi",4008,"btech")
# print(stu.name,stu.get_roll(),stu.course)   
#     def get(self):
#         return self.__roll
#     def set(self,section):
#         if section<0:
#             print("data wrong")
#         else:
#             self.__roll+=section
# stu=get_set("jahnavi",30)
# print(stu.get())
# stu.set(1)
# print(stu.get())



# class get_set:
#     def __init__(self,name,roll):
#         self.name=name
#         self.__roll=roll
#     @property
#     def get(self):
#         return self.__roll

#     def set(self,section):
#         if section<0:
#             print("data wrong")
#         else:
#             self.__roll+=section
# stu=get_set("jahnavi",30)
# print(stu.get)
# stu.set(1)
# print(stu.get)



# class Father:
#     def skills(self):
#         return "Father: gardening"

# class Mother:
#     def hobbies(self):
#         print("Mother: painting")

# class Child(Father, Mother):
#     pass

# c = Child()
# print(c.skills())    # Father: gardening
# c.hobbies()     # Mother: painting

# class A:
#     def show(self):
#         return "A"

# class B(A):
#     pass

# class C(A):
#     pass

# class D(B, C):         # combines hierarchical and multiple inheritance
#     pass
# d=D()
# print(d.show())    # A


# class Animal:
#     def sound(self):
#         return"Some generic animal sound"

# class Dog(Animal):
#     def sound(self):                 # overrides Animal.sound
#         print("Dog barks")

# class Cat(Animal):
#     def sound(self):                 # overrides Animal.sound
#         print("Cat meows")

# d=Animal()
# print(d.sound() )  # Some generic animal sound
# Dog().sound()       # Dog barks
# Cat().sound()       # Cat meows


# class circle:
#     def shapes(self):
#         print("i am cirlce")
# class triangle(circle) :
#     def shapes(self):
#         return "i am triangle"
# circle().shapes()
# sh=triangle()
# print(sh.shapes())


# class circle:
#     def __str__(self):
#         return"i am cirlce"
# class triangle(circle) :
#     def __str__(self):
#         return "i am triangle"
# #we will all class directly
# print(circle())
# print(triangle())

    

#Method Overloading
# class hellow:
#     def speak(self,a):
#         print("how are you")
#     def speak(a,b):
#         print("how are you ")


# class Bird:
#     def fly(self):
#         print("Most birds can fly")

# class Sparrow(Bird):
#     def fly(self):
#         return"Sparrow flies low"
    

# class Penguin(Bird):
#     def fly(self):
#         print("Penguins cannot fly")

# for b in [Bird(), Sparrow(), Penguin()]:
#     b.fly()
# Bird().fly()
# s=Sparrow()
# print(s.fly())
# Most birds can fly
# Sparrow flies low
# Penguins cannot fly

#instance method
# class qns:
#     def qns1(self):
#         return "this is the very first qns"
# ans=qns()
# print(ans.qns1())

# #static method
# class num:
#     @staticmethod
#     def is_even(n):

#         return n%2==0
# print(num.is_even(10))
        

# class encap:
#     def __init__(self,name,_ID,__erp):
#         self.name=name
#         self._ID=_ID
#         self.__erp=__erp
#         #self.__name=name
#     def get_met(self):
#         return self.__erp
#     def set_method(self,num):
#         if num<0:
#             print("invalid number")
#         else:
#             self.__erp=num
            

    #def detail(self):
        # return f"name is {self.name} , id is {self._ID},erp is {self.__erp}"
# stu=encap("jahnvi",783,100)
# stu.set_method(400)
# print(stu.get_met())
# print(stu.name)
# print("get method",stu.get_met())
# print(stu._encap__erp) #name mangiling to get private value
# #print(stu.__erp)
# # gets=encap()
# print(gets.get_met())


#read only (@property)
# class circle:
#     def __init__(self,radius):
#         self.radius=radius
#     @property
#     def area(self):
#         return 3.14*self.radius*self.radius
# ans=circle(5)
# print(ans.area)
# #ans.area=100


#student marks
# class students:
#     def __init__(self,marks):
#         self.__marks=marks
    
#     @property
#     def marks(self):
#         return self.__marks
#     @marks.setter
#     def seter(self,value):
#         if value<0:
#             print("Invalid Marks")
#         else:
#             self.__marks=value
#             return self.__marks
# stu=students(100)
# print(stu.seter)
# stu.seter=29
# print(stu.seter)

        
# ATM 
# class ATM:
#     def __init__(self,pin,balance):
#         self.__pin=pin
#         self.__balance=balance
#     @property
#     def balance(self):
#         return self.__balance
#     def verify_pin(self,x):
#         if self.__pin==x:
#             print("verifed")
#         else:
#             print("invalid pin")
#     def widraw(self,amount,pin):
#         if self.__pin==pin:
#             self.__balance-=amount
#             return self.__balance
#         else:
#                 return"invalid pin"
# acc=ATM(1234,5000)
# print(acc.balance)
# print(acc.widraw(3000,1233))

# import math

# class Square:
#     def __init__(self, side):
#         self.side = side

#     def area(self):
#         return self.side ** 2


# class Triangle:
#     def __init__(self, base, height):
#         self.base = base
#         self.height = height

#     def area(self):
#         return 0.5 * self.base * self.height


# class Circle:
#     def __init__(self, radius):
#         self.radius = radius

#     def area(self):
#         return math.pi * self.radius ** 2


# def print_area(shape):
#      print(shape.area())


# # Create objects
# square = Square(4)
# triangle = Triangle(6, 3)
# circle = Circle(5)

# # Print areas
# print_area(square)
# print_area(triangle)
# print_area(circle)    
    

# class duck:
#     def quack(self):
#         print("duck makes quack")
# class robot:
#     def quack(self):
#         print("robot makes alks")
# def earth(things):
#     things.quack()
# things2=duck()
# things3=robot()
# earth(things2)
# earth(things3)
    
        
# def count_up_to(n):
#     count = 0
#     while count <= n:
#         yield count
#         count += 1
# x=count_up_to(5)
# print(next(x))
# print(next(x))

# for number in count_up_to(5):
#     print(number)
# 1
# 2
# 3
# 4
# 5

# class Grandparent:
#     def home(self):
#         print("Grandparent's house")

# class Parent(Grandparent):
#     def car(self):
#         print("Parent's car")

# class Child(Parent):
#     def bike(self):
#         print("Child's bike")

# # c = Child()
# Child().home()      # Grandparent's house
# # c.car()       # Parent's car
# # c.bike()      # Child's bike


class Shape:
    def area(self):
        return 0

class Rectangle(Shape):
    def __init__(self, length, width):
        self.length = length
        self.width = width

    def area(self):
        return self.length * self.width

class Circle(Shape):
    def __init__(self, radius):
        self.radius = radius

    def area(self):
        return 3.14 * self.radius ** 2

def get_shape(things):
    print(things.area())

get_shape(Rectangle(10,5))



# shapes = [Rectangle(4, 5), Circle(3)]
# for s in shapes:
#     print(s.area())

# Shape()
# 20
# 28.26