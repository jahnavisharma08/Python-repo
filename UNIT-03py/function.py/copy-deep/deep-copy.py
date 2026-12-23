import copy
org=[2,3,4,5,[34,1],[6,7,8]]
cpy=copy.deepcopy(org)
cpy[4].append('hellow')
print(cpy)
print('after additon ',org)