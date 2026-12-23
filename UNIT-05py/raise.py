# def set_age(age):
#     if age<0:
#         raise ValueError("age cannot be negative")
#     return age
# try:
#     set_age(-5)
# except ValueError as e:
#     print("value error =",e)


# try:
#     x = 10 / 0
# except ZeroDivisionError:
#     print("Logging the error...")
#     raise                        # raises the same exception again


# try :
#     value=int(input("enter second number ="))
#     print(100/value)
#     raise ValueError("age cannot be negative")
# except(ValueError,ZeroDivisionError) as e:
#     print("error=",e)



try :
    value=int(input("enter second number ="))
    print(100/value)
except Exception:
    print("age cannot be negative")
except ZeroDivisionError:
    print("Second cannot be zero")
