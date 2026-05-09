class Employee:
    def __init__(self,name,salary):
        self.salary=salary
        self.name=name

    def display(self):
        print("Name:",self.name)
        print("Salary:",self.salary)

class Manager(Employee):
    def __init__(self, salary, name,bonus):
        super().__init__(salary, name)   
        self.bonus=bonus


    def showmanager(self):
        total_salary=self.bonus+self.salary
        print("Bonus:",self.bonus)
        print("Total salary:",total_salary)

class seniormanager(Manager):
    def __init__(self, salary, name, manager,perks):#perks=extra money/value
        super().__init__(salary, name, manager)  
        self.perks=perks

    def show_senior_manager(self):
        total=self.salary+self.bonus+self.perks
        print("Perks:",self.perks)
        print("final total package:",total)

name=input("Enter name=")
salary=float(input("Enter salary="))
bonus=float(input("Enter bonus="))
perks=float(input("Enter perks="))

s=seniormanager(name,salary,bonus,perks)
s.display()
s.showmanager()
s.show_senior_manager()