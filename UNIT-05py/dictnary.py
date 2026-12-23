import csv
students = [
    {"name": "Jahnavi", "age": 18, "marks": 98},
    {"name": "Parineeta", "age": 19, "marks": 92},
    {"name": "kirtika", "age": 18, "marks": 78},
    {"name":"poonam","age":18,"marks":79}
]
with open ("File_Handing/student.csv","w",newline="") as f:
    field=["name","age","marks"]
    writer=csv.DictWriter(f,fieldnames=field)
    writer.writeheader()
    writer.writerows(students)

# with open("File_Handing/student.csv","r") as f:
#     reader=csv.DictReader(f)
#     for row in reader:
#         print(row["name"],row["age"])


with open ("File_Handing/student.csv","a",newline="") as f:
    writer=csv.writer(f)
    writer.writerow(["priya",27,34])