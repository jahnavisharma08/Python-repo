def isLoggedIN(func):
    def Logged():
        print("I am a decorator a nd i did some work")
        #  result=func()
        #  print(result)
        func()
        print("I am a decorator and i did some work")
        # return 
        
    # return "Not loggedin"
    return Logged
@isLoggedIN   
def show_dashboard():
    print("showing dashboard")

# user_status=True
# isLoggedIN(user_status,show_dashboard)
# print(result)

result=show_dashboard()
print(result)