#1st    QNA
n=int (input('enter a no. ='))
for i in range (1,n+1):
    print("hello world")


#2nd QNS
n=int (input('enter a no. ='))
for i in range (1,n+1):
    print("the natural no. is =",i)


#3rd QNS
n=int (input('enter a no. ='))
for i in range (n,0,-1):
    print("reverse no =",i)


#4th QNA
n=int (input('enter a no. ='))
print (f'the multiple of {n} is :-')
for i in range (1,11):
    print(n*i)


#5th QNA
n=int (input('enter no. ='))
R=0
for i in range (1,n+1):
     R+=i
print (f'the sum upto {n} natural no. is {R}') 


#6th QNA
n=int(input("enter the no. ="))
r=1
for i in range (1,n+1):
   r*=i
print(f'the factorial {i} is {r}')


#7th QNA
n=int (input('enter the no. ='))
e=0
o=0
for i in range (1,n+1):
    if i%2==0:
        e+=i
    else:
        o+=i
print ("the sum of the all even no. is =",e)
print("the sum of all the odd no.is =",o)



#multiply with symbol question
n=int(input ('enter your no.='))
for i in  range(1,11):
    print(f'{n}x{i}={n*i}')

#08 factore QNS
n=6
for i in  range(1,7):
    if n%i==0:
        print(f'{i} is a factor of {n}')




#perfect no. QNS
n=28
sum=0
for i in range (1,n):
    if n%i==0:
         print('factor of 28 =',i)
         sum+=i
if sum==n:
    print('this is a perfect no ')
else:
    print("This is not a perfect no.")

#Prime no.
n=6
count=0
for i in range (1,n+1):
    if n%i==0:
        count=count+1
if count==2:
        print('prime')
else:
        print("not a prime no.")