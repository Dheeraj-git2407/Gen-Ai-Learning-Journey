# store the multiplication table generated in prblm 3 in a file named table.txt.

n = int(input("Enter the number: "))

l = [n*i for i in range(1,11)]
with open("table.txt","a") as f:
    f.write(str(l) + "\n")