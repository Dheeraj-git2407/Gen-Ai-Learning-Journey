# WAP to display a/b where a and b are integers and if b=0 display infinite by handling the zerodevision error .

try:
    a = int(input("Enter value of a: "))
    b = int(input("Enter value of b: "))
    print(a/b)
except ZeroDivisionError:
    print("Infinite")
else:
    print("Thank you ")
    
