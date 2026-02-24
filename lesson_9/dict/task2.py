grades = {"Анна": 5, "Борис": 4, "Виктор": 3, "Галина": 5, "Дмитрий": 2}
dict = {}
list = []
for key in grades:
    if grades[key] >= 4:
        list.append(key)
        dict[key] = grades[key]
print(dict)
print(list)