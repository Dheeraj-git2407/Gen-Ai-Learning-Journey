# Add a static meathod in problem 2 to greet the user with hello 

class calculator:
    @staticmethod
    def greet():
        print("Hey User welcome to program")

    def __init__(self,n):
        self.n=n

    def square(self):
        print(f"The square of number is: {self.n*self.n}")

    def cube(self):
        print(f"The cube of number is: {self.n*self.n*self.n}")

    def square_root(self):
        print(f"The square root of number is: {self.n**1/2}")

a=calculator(int(input("Enter The Number: ")))
a.greet()
a.square()
a.cube()
a.square_root()

