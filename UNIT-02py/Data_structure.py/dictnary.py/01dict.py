student={'name':"jahnnnn",
         "roll no.": "022",
         "subject":['python','web','azure'],
         "topic":("css","dit","vm"),
         "is a good person":False,
        "cgpa":9.8}
# print(student)


# student['is a good person']=True
# print(student['is a good person']) 
# print(student['topic'][1])
# student["subject"]="English"
# student['grade']='A'
# print("new dict=",student)
# print(student.get("name"))
# 
for key in student:
    print(key)
for key,value in student.items():
    print(key,value)
