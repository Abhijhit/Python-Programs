class A:
    def __init__(self, x):
        self.x = x

    def __add__(self, other):
        return self.x + other.x

b = A(10)
c = A(20)
print("Addition:", b + c)