class Student:
    def __init__(self,id,name):
        self.id=id
        self.name=name

    def display(self):
        print("Id:",self.id)
        print("Name:",self.name)

class Graduate(Student):
    def __init__(self, id, name,specialization):
        super().__init__(id, name)
        self.specialization=specialization

    def display_graduate(self):
        print("Specialization:",self.specialization)

class postgraduate(Graduate):
    def __init__(self, id, name, specialization,grade):
        super().__init__(id, name, specialization)
        self.grade=grade

    def display_postgraduate(self):
        print("Grade:",self.grade)

id=int(input("Enter student id="))
name=input("Enter name=")
sepicialization=input("Enter specialization=")
grade=float(input("Enter grade"))

p=postgraduate(id,name,sepicialization,grade)
p.display()
p.display_graduate()
p.display_postgraduate()
        