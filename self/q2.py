c = []

for i in range(10):
    t = int(input("Enter temperature in Celsius: "))
    c.append(t)

f = list(map(lambda x: (x * 9/5) + 32, c))

print("Temperature in Fahrenheit:", f)