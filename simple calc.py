def add(a,b):
    return a+b
def sub(a,b):
    return a-b
def multiply(a,b):
    return a*b
def division(a,b):
    if b==0:
        print("division by zero is not allowed")
    else:
        return a/b
while True: 
    a=float(input("Enter a number:"))
    b=float(input("enter a number:"))

    print("\n1. ADD")
    print("\n2. SUB")
    print("\n3. MULTIPLICATION")
    print("\n4. DIVISION")
    print("\n5.EXIT")

    choice=int(input("enter a choice(1-5):"))

   
    if choice==1:
        print("the addition of the two numbers is:",add(a,b))

    elif choice==2:
        print("the subtraction  of the two numbers is:",sub(a,b))

    elif choice==3:
        print("the multiplication of the two numbers is:",multiply(a,b))

    elif choice==4:
     print("the division  of the two numbers is:",division(a,b))

    elif choice==5:
        print("thank you you are exiting from the calculator the calculator! ")
        break
    else:
        print("invalid input")
    



    

