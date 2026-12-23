import random
print("Welcome to the Buckshot Roulett")
user=3
Dealer=3
for i in range (3):
    random_number=random.randint(0,3)
    Guess=int(input('Enter the number between 0 to 3='))
    if Guess==random_number:
        Dealer+=1
        print("-----🕉Lucky You🕉-----")
    elif Guess!=random_number:
        user-=1
        print("WRONG GUESS")
    
    if user==0:
        print('HAHAHA YOU GOT KILLED')
