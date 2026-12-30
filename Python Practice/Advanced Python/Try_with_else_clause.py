# We can use else with try block and it will execute if try block executes successfully else block will also execute with it and if try block fails then except block will run but else block will not run 

try:
    a = int(input("Enter a number: "))
    print(a)
except Exception as e:
    print("Invalid input")
else:
    print("thank you for using our programe ")
