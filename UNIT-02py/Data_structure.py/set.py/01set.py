#set are mutable and its data are immutable,therefor only immutable data can be added
Name="nitin"
#set are unorder
info={1,2,1,3,4,3,6,"lol",23.8}
# print(set(Name))
# print(info)
#print(info[0]) #,unorder therefor can't get values from index
# m=[6,8,9,6]
# tup=(64,437,81)
# st="gigi"
# # info.add(m)
# info.add(tup)
# info.add(st)
# print(info)
# info.update(m)
# print(info)
print(info.pop())#randomly give value
print(info.discard(77))
info.discard(1)
print(info)


a={1,2,3,4}
b={3,4,5,6}
print(a.union(b))
