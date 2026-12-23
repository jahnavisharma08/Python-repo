# class car:
#      a=12 #attribute
#      def hellow():
#           print("hiii")
# #you can access attribute only after accessing class
# print(car.a) # accessing attribute
# car.hellow() # accessing methods

#object

# class bags:
#     name="bag_company"
#     def details(self):
#         print("this company  creats bags")
# reebok=bags() # this is OBJECT
# company=bags()
# print(company.name)# accessing using multiple object
# print(bags.name)
# print(reebok.name)# object calling attributes
# reebok.details()  #use self in def ,else cause error

# class Bags:
#     def __init__(self,material,zips,pockets):
#        self.material=material
#        self.zips=zips
#        self.pockets=pockets
# reebok=Bags("leather",3,4)
# print(reebok.material)
# campus=Bags("polyster",5,6)
# print(campus.material)

# class Animal:
#     a=12 #class attribute
#     def __init__(self,name ):
#        self.name=name #object and attribite # object/instance attribute
#     def hellow(self): #instance/object method
#         print("how are you")

#     @classmethod
#     def details(self):
#         print("hii my name is john")
#     @staticmethod
#     def call():
#         print(" hellow i am static method")

#objv=Animal("tiger")
#print.objv()
#print.details()


#Inheritance

# class animal: #parent class
#     a=122
#     def __init__(self,name ):
#        self.name=name 
#     def details(self):
#         print(f" hello your name is {self.name}")
# class humans(animal): #child class , this has all the power to access attributes and method of parent class
#     pass
# obj=animal("leon")
# obj2=humans("ada")
# obj2.details()
# print(obj2.a)
# SINGLE_LEVEL-INHERTANCE
# class Bagfactory:
#     def __init__(self,material,zips,pockets):
#         self.material=material
#         self.zips=zips
#         self.pockets=pockets
#     def details(self):
#         print("your bag details are ")
#         print(self.material)
#         print(self.zips)
#         print(self.pockets)

# class Reekbok(Bagfactory):
#     def __init__(self, material, zips, pockets,colour):
#         super().__init__(material, zips, pockets)
#         self.colour=colour
#     def details(self):
#         print(self.colour)
#         return super().details()
# # multilevel inhertance
# class Campus(Reekbok):
#     def __init__(self, material, zips, pockets, colour):
#         super().__init__(material, zips, pockets, colour)
    
    
# Bag1=Bagfactory("leather",3,4)

# MULTIPLE INHERITANCE
# class Animal:
#     def __init__(self,name):
#         self.name=name
# class Humans:
#     def __init__(self,id):
#      self.id=id

# # class Robot(Animal,Humans):
# #    def __init__(self, name):
# #       super().__init__(name)

# class Robot(Humans,Animal):

#    def __init__(self, id,name):
#       Humans.__init__(self,id)
#       Animal.__init__(self,name)
# robo=Robot(204,"chitthi")
# print(robo.id)
        
#POLYMORPHISM


# class animal:
#     def speak(self):
#         print("animals cant't speak")
# class human:
#     def speak(self):
#         print("we are humans , we can speak")
# obj=animal()
# obj2=human()
# obj.speak()
# obj2.speak()
    
#method overriding(we need inheritance)
# class Animal:
#     a=39
#     def __init__(self,name):
#         self.name=name
#     def details(self):
#         print(f" your name is {self.name}")
# class Human (Animal):
#     b=17239
#     def __init__(self, name):
#          super().__init__(name)
#     def details(self):
#         print(f"your info is {self.name} and this is all we have")
# #     def info(self):
# #         print(f"your info is {self.name} and is all we get") 
# #when parent and child both have same method name so the child method will override the parent one .
    
# obj=Human("Harsh")
# obj.details() #it will call human , bcoz u'r ,main class is human 
# # obj.details()
# # obj.info()
# # print(obj.a)
# # print(obj.b)


#METHOD OVERLOADING
# class hello:
#     def speak(self,a,b,c=None):
#         if c is not None:
#             return a+b+c
#         return a+b
#         print(f"how {a} ,how are you { b}")
#     def speak(self,a,b):
#         print("how are you")

#ENCAPSULATION
# class Animal:
#     a=122
# on=Animal()
# print(on.a)

# class Factory:
#     # name="KIA" #public attribute
#     __name="KIA" #now this becomes private
#     def __init__(self,type,tyre,color):
#         self.color=color #public oject attribute
#         self.__tyre=tyre # private object
#         self.type=type
#     def detail(self):
#         print("hello your details are :")
# obj=Factory("sedan","MRF","black")
# #obj.name="maruti"
# #print(obj.name)
# print(obj.__tyre)

class hello:
    __a=12
    @classmethod
    def info(cls):
        print(cls.__a)
obj=hello()
#print(obj.__a)