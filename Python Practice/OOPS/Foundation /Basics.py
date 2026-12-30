class dog:
    def __init__(self, name , breed,owner):#__init__ method is a constructor that initializes the attributes of the class
        self.name = name #self is a reference to the current instance of the class and is used to access variables that belong to the class
        self.breed = breed
        self.owner = owner
    def bark(self):
        print("woof woof")


class owner:
    def __init__(self, name, address ,contact):
        self.name = name
        self.address = address
        self.phone  = contact
owner1 = owner("Dheeraj", "Ghaziabad", "1234567890")
owner2 = owner("Vanshika","Ghaziabad", "8494638364")


dog1 = dog("husky", "siberian", owner1)
dog1.bark()
print(dog1.name)
print(dog1.owner.name)

dog2 = dog("buddy", "labrador",owner2)
dog2.bark()
print(dog2.owner.name)
print(dog2.name)


'''
1) Class - its like a blueprint for creating objects it defines what attributes,data,function or meathods that the object created from this class will have 
2) object - an object is an instence of a class
3) meathods - any function defined inside a class they define what behaviour or actions an object can perform 
4) self parameter - self refres to the instence of all the specific object of class itself '''

