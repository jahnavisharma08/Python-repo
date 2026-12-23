n=37621
largest=0

while n>0:
    d=n%10
    if largest<d:
        largest=d
    n=n//10
print(largest)



          