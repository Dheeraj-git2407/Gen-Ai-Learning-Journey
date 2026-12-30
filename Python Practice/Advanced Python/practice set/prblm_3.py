# Write a lsit comprehension to print a lsit which contain the multiplication table of a user enterd number 
n = int(input("Enter the number: "))

l = [n*i for i in range(1,11)]
print(l)