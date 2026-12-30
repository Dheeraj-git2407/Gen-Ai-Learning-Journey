class employee:
    def __init__(self):
        print("Constructor of Employee")
    a=1

class programmer(employee):
    def __init__(self):
        print("Constructor of Programmer")
    b=2

class Manager(programmer):
    def __init__(self):
        super().__init__()  # This is used when i want that with the constructor of manager construcuter of programmer also runs means the constructor of parent chain also runs....
        print("constructor of Manager")
    c=3

o = Manager()
print(o.a,o.b,o.c)
