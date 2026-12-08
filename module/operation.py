import add
import div
import mul
import sub
class main:
    def add(self):
        a=int(input("Enter the number"))
        b=int(input("Enter the number"))
        print(add(a,b))
    def sub(self): 
            a=int(input("Enter the number"))
            b=int(input("Enter the number"))
            print(sub(a,b))
    def div(self):   
            a=int(input("Enter the number"))
            b=int(input("Enter the number"))
            print(div(a,b))
    def mul(self):
            a=int(input("Enter the number"))
            b=int(input("Enter the number"))
            print(mul(a,b))
m1=main()
while True:
    print("\n")
    print(1,"addition")
    print(2,"substraction")
    print(3,"divison")
    print(4,"multiplication")
    print(5,"Exit")
    
    ch=int(input("\n Enter Your Chocie: "))
    if ch==1:
        m1.add()
    elif ch==2:
        m1.sub()
    elif ch==3:
        m1.div()
    elif ch==4:
        m1.mul()
    elif ch==5:
        break
    else:
        print("invalid choice")
    
    