nums = (4, 7, 2, 9, 4, 1, 7, 4, 3, 9)
score = 0
seven = 0
for i in range(len(nums)):
    if nums[i] == 4:
        score += 1
    elif nums[i] == 7 and seven != 1:
        seven += i
print(seven)
print(score)