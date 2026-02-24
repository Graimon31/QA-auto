students = [
    ("Анна", "Python"),
    ("Борис", "Java"),
    ("Виктор", "Python"),
    ("Галина", "C++"),
    ("Дмитрий", "Python")
]
d = {}
for i in range(len(students)):
    if students[i][1] in d:
        if isinstance(d.get(students[i][1]), list):
            d[students[i][1]].append(students[i][0])
    else:
        d[students[i][1]] = [students[i][0]]
print(d)