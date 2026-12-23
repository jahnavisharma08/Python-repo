e=int(input("total no. of password ="))
if e<=6 and e>=0:
    print("weak password")
elif e>=6 and e<=10:
    print("medium password")
elif e>=10:
    print("strong password")
else:
    print("invalid")