temp = []

for i in range(10):
    t = float(input("Enter temperature in Celsius: "))
    temp.append(t)

f = list(map(lambda c: (c * 9/5) + 32, temp))

print("Temperatures in Fahrenheit:", f)