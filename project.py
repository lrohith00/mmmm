students = {}

def add_student(name, marks):
    students[name]=marks
    print("students added")

def display_students():
    for name,marks in students.items():
        print(name, ":", marks)

add_student("rohith",85)
add_student("khaizer",90)

display_students()