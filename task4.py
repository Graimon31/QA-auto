random_list = [36, -23, -21, -19, 44, -35, 7, 23, 34, 27, -6, 6, 5, 4, -4, 6, -9, -6, -10, 5, 9, -5, 8, 6, 1]
iter_random_list = [random_list[i] for i in range(len(random_list)) if (-10 < random_list[i] < 10 and random_list[i] % 2 == 0)]
print(sorted(iter_random_list))