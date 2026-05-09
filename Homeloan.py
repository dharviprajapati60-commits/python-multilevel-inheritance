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

    def emi(self,year):
        total_interest=(self.loan_amount*self.interest_rate*year)/100
        total_amount=self.loan_amount+total_interest
        return total_amount/(year*12)
    
class Homeloan(Loan):
    def __init__(self, id, name, loan_amount, interest_rate,property_value):
        super().__init__(id, name, loan_amount, interest_rate)
        self.property_value=property_value


    def check_eligliblity(self):
        if self.loan_amount<=0.8*self.property_value:
            print("Eligible for home loan")
        else:
            print("not eligible for home loan")

    def show(self,years):
        self.display()
        print("Loan amount:",self.loan_amount)
        print("Interest rate:",self.interest_rate)
        print("Property value:",self.property_value)
        print("monthly emi:",self.emi(years))
        self.check_eligliblity()


id=int(input("Enter account number="))
name=input("Enter name=")
loan_amount=float(input("Enter loan amount="))
interest_rate=float(input("Enter interest rate="))
property_value=float(input("Enter property value="))
years=int(input("Enter years="))

h=Homeloan(id,name,loan_amount,interest_rate,property_value)
h.show(years)


        