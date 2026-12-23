# file_obj=open("File_Handing/Notes.txt","w")
# file_obj.write("I am a first year student")
# file_obj.write("\nIts already end sem")
# file_obj.close()


# file_obj=open("File_Handing/Notes.txt","r")
# print(file_obj.read())
# file_obj.close()

with open("File_Handing/Notes.txt","w") as f:
    f.write("hello")
print(f.closed)
print(f.name)
print(f.mode)
f.close()