pet=input("enter in small char weather your pet is cat , dog =")
age=int(input("enter your pet age ="))
if pet=='dog':
    if age<=2 and age>=0:
        print("puppy food")
    elif age>=2:
        print("senior dog food")
if pet=='cat':
    if age<=5 and age>=0:
        print("kitten food")
    elif age>=5:
        print('senior cat food')
