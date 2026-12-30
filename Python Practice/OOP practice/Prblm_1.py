#Create a class "programmer" for storing information of few programmer working at microsoft 
class programmer:
    company = "Microsoft"
    def __init__(self,name,salary,pincode):
        self.name=name
        self.salary=salary
        self.pincode=pincode

info=programmer("Dheeraj",1200000,201005)
print(info.name,info.salary,info.pincode)