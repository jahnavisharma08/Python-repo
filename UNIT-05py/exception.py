# try:
#     with open("File_Handing/fle.txt","r") as f:
#         print(f.read())
# except FileNotFoundError:
#     print("file not found")

# age=None
# try:
#     age=int(input("enter your age:"))
#     if (age>18):
#         print("eligible to vote")
#     else:
#         print("not eligible to vote")
# except ValueError as e:
#     print("please enter a valid value",e)
# else:
#     print("success",age)
# finally:
#     print("try->expect and else too")
# # print(f"you are safe with your age {age}")
# print("your age is =",age)


# while True:
#     try:
#         n=int(input("enter new password ="))
#         print("your password is",n)
#         exit()
#     except ValueError:
#         print("please enter valid integer value")
#     finally:
#         print("Thank you")


# def set_age(age):
#     if age<0:
#         raise ValueError("age is in negative")
#     else:
#         return age
# try:
#     n=int(input("enter your age ="))
#     result=set_age(n)
# except ValueError as e:
#     print(e) 
#     raise   


# try:
#     age=int(input("enter your age ="))
#     print("Your age is =",age)
# except :
#     print("please enter a valid age ")


# try :
#     name=input("Enter your name =")
#     print("welcome ,",name)
# except:
#     print("Please enter name in alphabet inly")
# else:
#     print("You entered =", name)
# finally:
#     print("thank you")


# def division(a,b):
#     try:
#         result=a//b
#     except ZeroDivisionError:
#         print("b is zero")
#     else:
#         print(" your answer is ")
#         return result
#     finally:
#         print("Code executed successfully")
# print(division(44,2))

while True:
    try:
        num=int{input("enter your no.")}
        break
    except ValueError:
        print