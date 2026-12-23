# def sum(*add):
#     addi=0
#     for i in add:
#         addi=addi+i
#     print('the sum of no. is ',addi)
# sum(1,2,3)



# def largest(*x):
#     l=-1
#     s=0
#     for i in x:
#         if i>s:
#             l=i
#             s=l
#     print (l)
# largest(2,3,4,5,6,7)




def detail(**num):
    print('Detail',num)
detail(sub1='english',sub2='hindi',sub3 ='maths')


def combine(*sub,**namenmarks):
    print('subject=',sub)
    print('name and marks=',namenmarks)
combine('python','web','azure',hey=36,hii=37,hellow=35)












