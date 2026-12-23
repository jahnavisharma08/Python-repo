lst=[2,3,4,-5,3]
def check(a):
    return a<=0
new =list(filter(check,lst))
print(new)