def greet(): #function declaration 
    print("good night") #statement
greet()# function calling



def great_username(name): #name->parameter (given in the function )
    print(f" hellow  {name} hellow")
great_username("barbie ")
great_username("ken")  #ken->argument (while calling a function )

#in_build function 
# print(),
# set(),
# list(),
# dict()


def sum(a,b):
    result=a+b
    return result 

total=sum(1,2)
print(total)