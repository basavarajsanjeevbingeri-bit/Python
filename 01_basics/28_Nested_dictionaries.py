students = {
    "Rama" : {"Roll_no" : 27, "Age" : 35, "Status" : "Married"},
    "Lakshmana" : {"Roll_no" : 31,"Age" : 32 , "Status" : "Married"}
    
}

print(students["Rama"])

students["Lakshmana"]["Phone_n0"] = 9876543210

print(students)

del students["Lakshmana"]["Phone_n0"]

print(students)