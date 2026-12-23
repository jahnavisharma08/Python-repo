lst=[2,3,4]
# def cube(x):
#     return x**3
# new=[]
# for item in lst :
#     new.append(cube(item))
# new=list(map(cube,lst))
# print(new)
# x=[2,23,3,4]
# new=tuple(map(lambda x:x**3 ,x))
# print(new)

def sum_to_n(n):
    if n <= 0:
        return 0
    return n + sum_to_n(n-1)
print(sum_to_n(3))