a=[]
b=[]

print("enter first matrix:")
for i in range(2):
    row=[]
    for j in range(2):
        row.append(int(input("enter element:")))
    a.append(row)

print("enter second matrix:")
for i in range(2):
    row=[]
    for j in range(2):
        row.append(int(input("enter element:")))
    b.append(row)
c = []
for i in range(2):
    row = []
    for j in range(2):
        row.append(a[i][j] + b[i][j])
    c.append(row)

print("Addition of two matrices:")
for row in c:
    print(row)   