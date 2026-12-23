# with open("File_Handing/sample01.txt","w") as f:
#     f.write("hello i am the first call")
#     f.write("\nhello i am the second call")
# # with open("File_Handing/sample01.txt","w") as f:
# #     f.write("hello i am the third call")
# #     f.write("\n hello i am the forth call")

# with open("File_Handing/sample01.txt","a") as f:
#     f.write("\nhello i am the third call")
#     f.write("\nhello i am the forth call")
# with open("image/DINO.jpg","rb") as f:
#     data=f.read()
#     print(data)
# with open("File_Handing/pic.jpg","wb") as src:
#     src.write(data)

# 1
# with open ("File_Handing/content.txt","w")as f:
#     f.write(" hellow")
#     f.write(" hiii")
#     f.write("hola")

# # 2
# with open ("File_Handing/content.txt","w")as f:
#     f.write("\nhellow")
#     f.write("\nhiii")
#     f.write("\nhola")


#3
# dts=["hellow\n","hiii\n","hola\n"]
# with open ("File_Handing/content.txt","w")as f:
#     f.writelines(dts)



# READ

# 1
# with open("File_Handing/content.txt","r") as f:
#     contents=f.read()
#     print(contents)


# # 2
# with open("File_Handing/content.txt","r") as f:
#     contents=f.readline()
#     print(contents)



# # 3
# with open("File_Handing/content.txt","r") as f:
#     contents=f.readlines()
#     print(contents)



# 4
# with open("File_Handing/content.txt","r") as f:
#     for line in f:
#         print(line.strip())


# TELL&SEEK
with open("File_Handing/content.txt","r") as f:
    # print(f.tell())
    # f.seek(5)
    # print(f.tell())
    print(f.read(100))
    # f.seek(100)
    # print(f.readlines())
    print(f.tell())
    
