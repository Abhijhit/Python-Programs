# Class A
class A:
    def getdata(self):
        self.id = int(input("Enter Employee ID: "))
        self.name = input("Enter Employee Name: ")
        self.designation = input("Enter Designation: ")
        self.department = input("Enter Department: ")


# Class B
class B(A):
    def salary(self):
        self.basic = int(input("Enter Basic Salary: "))
        self.da = self.basic * 0.10
        self.hra = self.basic * 0.20
        self.ta = self.basic * 0.05
        self.gross = self.basic + self.da + self.hra + self.ta


# Class C
class C(B):
    def deduction(self):
        self.ded = self.basic * 0.10
        self.net = self.gross - self.ded

    def display(self):
        print("\nEmployee Details")
        print("ID:", self.id)
        print("Name:", self.name)
        print("Designation:", self.designation)
        print("Department:", self.department)
        print("Basic Salary:", self.basic)
        print("DA:", self.da)
        print("HRA:", self.hra)
        print("TA:", self.ta)
        print("Gross Salary:", self.gross)
        print("Deduction:", self.ded)
        print("Net Salary:", self.net)


obj = C()
obj.getdata()
obj.salary()
obj.deduction()
obj.display()