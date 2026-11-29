students = {
    "Rama" : 100,
    "Lakshmana" : 94, 
    "Ravana" : 2,
    "Jambavanta" : 65
}

for student in students:
    if students[student] >= 91 and  students[student] <= 100:
        print(f"The student {student} got A+ grade")
    elif students[student] >=81 and students[student] <= 90:
        print(f"The student {student} got A grade")
    elif students[student] >=71 and students[student] <= 80:
        print(f"The student {student} got B+ grade")
    elif students[student] >=61 and students[student] <= 70:
        print(f"The student {student} got B grade")
    elif students[student] >=51 and students[student] <= 60:
        print(f"The student {student} got C grade")
    elif students[student] >=31 and students[student] <= 50:
        print(f"The student {student} got B grade")    
    else:
        print(f"The student {student} failed")    