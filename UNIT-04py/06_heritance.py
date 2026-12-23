#binary scerch
#Multiple inheritance
# class father:
#     def father(self):
#         print("father is father")
# class mother:
#     def mother(self):
#         print("mother is mother")
# class child(mother,father):
#     pass
# myself=child()
# myself.father()
# myself.mother()

#hybrid inheritance
class A:
    def show(self):
        print("A")
        
class B(A):
    pass

class C(A):
    pass

class d(B):         # combines hierarchical and multiple inheritance
    pass

we_get=d()
we_get.d() 
# we_get.C()    