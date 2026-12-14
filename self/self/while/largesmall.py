numbers = [10, 20, 30, 40]
max = numbers[0]
min = numbers[0]

for num in numbers:
    if num > max:
        max = num
    elif num < min:
        min = num

print("the max is", max)
print("the min is", min)