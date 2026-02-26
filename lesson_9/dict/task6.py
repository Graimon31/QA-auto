students = ["Анна", "Борис", "Виктор", "Галина"]
students_2 = dict.fromkeys(students)
for key in students_2:
    students_2[key] = 18
print(students_2)