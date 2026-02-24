country = {"Россия": "Москва", "Латвия": "Рига", "ОАЭ": "Абу-Даби", "Грузия": "Тбилисси"}
s = input("Введите строку: ")
for key in country:
    if country.get(key) == s:
        print(key)
        break
else:
    print("Страна не найдена")