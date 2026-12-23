# try:
#     a=int(input("enter th 1st no. :"))
#     b=int(input("enter the 2nd no. :"))
#     print("result:",a/b)
# except ZeroDivisionError:
#     print("please enter a value greater than 0")
# except ValueError:
#     print("you should enter a valid integer")
# print("complete")

try:
    a=int(input("enter th 1st no. :"))
    b=int(input("enter the 2nd no. :"))
    print("result:",a/b)

except ZeroDivisionError:
    print("value should  not be zero")
except ValueError:
    print("value should be zero")

except Exception:
    print("general error")
print("complete")


