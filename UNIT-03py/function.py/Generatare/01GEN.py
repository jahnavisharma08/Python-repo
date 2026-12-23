# def generator():
#     for i in range(0,5):
#         yield i

# print(generator())
# print(generator())
# print(generator())
# print(generator())
def generator():
     for i in range(0,5):
        yield i
# result=int(generator())
print(type(generator()))
for val in generator():
    print(val)