class Account:
    def __init__(self,id,name):
        self.id=id
        self.name=name

    def display(self):
        print("Id:",self.id)
        print("Name:",self.name)

class Loan(Account):
    def __init__(self, id, name,loan_amount,interest_rate):
        super().__init__(id, name)
        self.loan_amount=loan_amount
        self.interest_rate=interest_rate

    def emi(self,years):
        total_interest=(self.loan_amount*self.interest_rate*years)/100
        total_amount=self.loan_amount+total_interest
        return total_amount/(years*12)
    

class Educationloan(Loan):
    def __init__(self, id, name, loan_amount, interest_rate,course_duration):
        super().__init__(id, name, loan_amount, interest_rate)
        self.course_duration=course_duration

    def moratorium_period(self):
        return self.course_duration +1
    
    def display(self):
        print("Loan Amount:",self.loan_amount)
        print("Interest Rate:",self.interest_rate)
        print("coure duration:",self.course_duration,"year")
        print("matrorpiu period:",self.moratorium_period(),"year")

id=int(input("Enter id="))
name=input("Enter name=")
loan_amount=float(input("Enter loan amount="))
interest_rate=float(input("Enter interest rate="))
course_duration=int(input("Enter course duration="))

e=Educationloan(id,name,loan_amount,interest_rate,course_duration)
e.display()
e.moratorium_period()