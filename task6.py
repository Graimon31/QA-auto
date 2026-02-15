list = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20]
iter_list = ["четное" if list[i] % 2 == 0 else "нечетное" for i in range(0, len(list))]
print(iter_list)