from abc import ABC, abstractmethod

class Student(ABC):
    @abstractmethod
    def display(self):
        pass

class Details(Student):
    def display(self):
        print("Student Name: Abhijit")
        print("Roll No: 101")
        print("Class: BBA(CA)")
        print("College: MES College")

obj = Details()
obj.display()