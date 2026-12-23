# lst=[2,3,45,2,6,7,7]
# new_lst=set(lst)
# print("The new list without duplicate element",new_lst)
def remove_duplicate(lst):
    new_lst=[]
    for i in lst :
        if i not in new_lst:
            new_lst.append(i)
    return new_lst

lst=[2,3,45,2,6,7,7,4,4,2,7]
print(remove_duplicate(lst))






