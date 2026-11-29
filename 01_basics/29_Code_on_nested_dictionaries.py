students = [
    {
        "Name" : "Rama",
        "Age" : 27,
        "Roll_no" : 1,
        "Course" : "Medicine"
    },
    {
        "Name" : "Lakshmana",
        "Age" : 25,
        "Roll_no" : 2,
        "Course" : "Engineer"
    }    
]
print(students)

def add_new_member(name,age,roll_no,course):
    new_student = {}
    new_student["Name"] = name
    new_student["Age"] = age 
    new_student["Roll_no"] = roll_no
    new_student["Course"] = course
    students.append(new_student)


add_new_member("Sita",26,3, 'Scientist')
print(students)