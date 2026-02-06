students = [
    {"name": "Anna", "grade": 90},
    {"name": "Oleg", "grade": 75},
    {"name": "Ivan", "grade": 90},
    {"name": "Maria", "grade": 60}
]

def sort_students(students):
    list_of_students = [] #list of students with grade >= 80
    for student in students:
        if student["grade"] >= 80:
            list_of_students.append(student["name"])
    return list_of_students

print(sort_students(students))
        