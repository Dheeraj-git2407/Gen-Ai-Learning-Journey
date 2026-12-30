# Create a class with a class attribute a; cretae an object from it and set a directly using object.a=0. Does this change the class attribute ??

class demo:
    a=5
object=demo()
print(object.a)
object.a = 0
print(object.a)

'''The answer is no object.a=0 will not change the class attribute instead it will create instance attribute '''
