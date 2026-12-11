num = int(input("Enter number: "))

s = 0
for i in str(num):
    s = s + int(i) ** 3

if s == num:
    print("Armstrong Number")
else:
    print("Not Armstrong Number")