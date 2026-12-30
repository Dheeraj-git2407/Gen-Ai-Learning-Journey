class employee:
    a=1

    @classmethod # it is bound to class not with the object 
    def show(cls): # .cls will take the value of a which is in class not of the value of instance attribute .
        print(f"The class attribute of a is: {cls.a}")

e = employee()
e.a = 45 #this will show the value 45 on execution if i have added self.a above because self meathod takes the value of instance attribute 

e.show() 