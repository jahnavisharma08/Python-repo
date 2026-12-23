def sum(func,a,b):
    func()
    return a+b
def greet():
    print("heloow!!")  
def clac(myfunc,myfunc2,val1,val2):
    return myfunc(myfunc2,val1,val2)

print(clac(sum,greet,5,3))
#higher order function=it holds another function as a para meter 
# eg:- print(len(student)) 
 
