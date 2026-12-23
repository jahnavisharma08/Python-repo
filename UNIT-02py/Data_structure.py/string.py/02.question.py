n="Hii how are you"
n_lower=n.lower()

count=0
for i in range(0,len(n_lower)):
    if n_lower[i] in "aeiou":
        count+=1
print(count)
