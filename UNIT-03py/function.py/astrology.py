import datetime
import random
name=input("enter your name :")
date_time=datetime.date.today()
luckyno=random.randint(1,100)
print(f"Hello {name}, today's date is {date_time} and lucky number is {luckyno}")