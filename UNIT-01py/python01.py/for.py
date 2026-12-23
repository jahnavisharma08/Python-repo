print(" hellow world" *100)
#for have range, and while have condition
for i in range(1,100):
  print ('helloo world')
for i in range (100,4,-1):
   print(i)


n=73
print (f'table of {n}\n')
for i in range(1,11):
   print(n*i)


n=73
print("table of 73 in reverse is")
for i in range(10,0,-1):
   print(n*i)


n=390
s=0
for i in range(1,n+1):
   s=s+i
print(f'the sum of {n} is {s}')

#sum question
n=5
result=-1
for  i in range (1,n+1):
  result =result+i
  print(f'result in {i} iteration is {result}')


#even no. question
n=int(input('enter the number ='))
print('the even no.in range =')
for i in range (1,n+1):
   if i%2==0:
       print(i)



n=int(input("enter the no. to fin its factorial="))
r=1

for i in range (1,n+1):
   r*=i
print('the factorial is=',r)






