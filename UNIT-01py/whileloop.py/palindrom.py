n=456
original=n
rev=0
ispalindrome=True
while n>0:
    digit=n%10
    rev=rev*10+digit
    n=n//10
if original !=rev:
    ispalindrome=False
else:
    print('palindrome')