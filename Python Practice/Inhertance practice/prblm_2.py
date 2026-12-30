class animals:
    pass
class pets(animals):
    pass
class dogs(pets):
    @staticmethod
    def bark():
        print("bow!! Boww!!")

d = dogs()
d.bark()
