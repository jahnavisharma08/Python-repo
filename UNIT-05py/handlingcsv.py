import csv

# with open ("File_Handing/student.csv","w",newline="") as f:
#     writer=csv.writer(f)
#     writer.writerow(["name", "age", "marks"])        
#     writer.writerow(["Ravi", 20, 85])
#     writer.writerow(["Priya", 22, 92])
#     writer.writerow(["Aman", 21, 78])
     
content=[
   ["abc", 20, 85],
    ["Pvc", 22, 92],
    ["jcb", 21, 78]]
with open ("File_Handing/student.csv","w",newline="") as f:
    writer=csv.writer(f)
    writer.writerow(["name", "age", "marks"]) 
    writer.writerows(content)       


with open ("File_Handing/student.csv","r",) as s:
    # reader=csv.reader(f,delimiter="\t")
    # or
    reader=csv.reader(s,delimiter="\t")
    
    for row in reader:
        print(row)

# READ

# 1
# with open ("File_Handing/student.csv","r") as f:
#     read=csv.reader(f)
#     for str in read:
#         print(str)


# 2
# with open ("File_Handing/student.csv","r") as f:
#     reader=csv.reader(f)
#     next(reader) #this will skip the 1st row , i.e;header
#     for row in reader:
#         name=row[0]
#         age=int(row[1])
#         marks=int(row[2])
#         print("Name=",name,"Age=",age,"Marks=",marks)

# USE OF DICTIONARY
# 

# students = [
# #     {"name": "Ravi", "age": 20, "marks": 85},
#     {"name": "Priya", "age": 22, "marks": 92},
#     {"name": "Aman", "age": 21, "marks": 78}
    
# ]
# with open ("File_Handing/student.csv","w",newline="") as f:
#     fields=["name","age","marks"]
#     writer=csv.DictWriter(f,fieldnames=fields)
#     writer.writeheader()
#     writer.writerows(students)


# with open ("File_Handing/student.csv","r",newline="") as f:
#     reader=csv.DictReader(f)
#     for row in reader:
#         print(row["name"],row["age"])



# topper_name=""
# higest=-1

# with open ("File_Handing/student.csv","r",newline="") as f:
#     for row in csv.DictReader(f):
#         mark=int(row["marks"])
#         if mark>higest:
#             higest=mark
#             topper_name=row["name"]
# print(" The topper is ",topper_name, "with" ,higest)    


# AVERAGE MARKS 
total=0
count=0
with open("File_Handing/student.csv","r",newline="") as f:
    for row in csv.DictReader(f):
        total+=int(row["marks"])
        count+=1
print("The Average is =", total/count)
