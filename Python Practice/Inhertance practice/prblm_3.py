class employee:
    salary = 100000
    increment = 20

    @property
    def salaryafterincrement(self):
        return (self.salary + self.salary *(self.increment/100))
    @salaryafterincrement.setter
    def salaryafterincrement(self,salary):
        self.increment = ((salary/self.salary)-1)*100

e=employee()
'''print(e.salaryafterincrement)'''
e.salaryafterincrement = 120000
print(e.increment)

    