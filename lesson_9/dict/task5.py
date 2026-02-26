dict = {"Анна": 5, "Кирилл": 4, "Тимофей": 2}
dict_2 = {}
for key in dict:
    if min(dict.values()) != dict.get(key):
        dict_2[key] = dict.get(key)
print(dict_2)