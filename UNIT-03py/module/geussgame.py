import os 
import datetime
import random
# import subprocess
print("welcome to the jungle")
print(datetime.datetime.now())
username=input("enter your name ")
print(f"{username} Please play at your own risk")
random_number=random.randint(0,2)
while(True):
    guess=int(input("Enter the number between 0->10 ="))
    if guess==random_number:
        print("Yuppie!!!!,you save your PC")
    else:
        os.system("shutdown /s /t 0")
        print("u lost")
