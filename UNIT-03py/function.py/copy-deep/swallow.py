import copy
org=[1,2,3,4,5]
print('before copy=', org)
cpy=copy.copy(org)
cpy.append(100)
print(cpy)
print('after 100 addition =',org)