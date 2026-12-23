#ADDITION 
# class Math:
#     def __init__(self,x,y):
#         self.x=x
#         self.y=y
#     def __add__(self, other): #other have value of p
#         return Math(self.x + other.x, self.y+other.y)
#     def __str__(self):
#         return f"{self.x , self.y}"
# m=Math(2,3)
# p=Math(3,4)

# sum=m+p # here "+" mean  Math.__add__(m,p)  
# print(sum)  


# substraction
class Math:
    def __init__(self,x,y):
        self.x=x
        self.y=y
    def __sub__(self, other): #other have value of p
        return Math(self.x - other.x, self.y-other.y)
    def __str__(self):
        return f"{self.x , self.y}"
m=Math(4,5)
p=Math(3,4)

substract=m-p # here "+" mean  Math.__sub__(m,p)  
print(substract)  