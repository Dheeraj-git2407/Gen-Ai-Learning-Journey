# We can also raise exceptions in python if we want to raise it 
a = int(input("Enter first number: "))
b = int(input("Enter second number: "))
if (b == 0):
    raise ZeroDivisionError("Hey you suck!!!! You can't divide by zero ")
else:
    print(f"The Division of a/b is {a/b}")
