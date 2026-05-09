class vehicle:
    def __init__(self,brand):
        self.brand=brand
        

    def display(self):
        print("Brand:",self.brand)
        

class car(vehicle):
    def __init__(self, brand, model):
        super().__init__(brand)
        self.model=model

    def car_display(self):
        print("Model:",self.model)

class Electriccar(car):
    def __init__(self, brand, model,battery):
        super().__init__(brand, model)
        self.battery=battery

    def display_electriccar(self):
        print("Battery:",self.battery)

    def charging_cost(self):
        cost=self.battery*10
        print("Charging cost:",cost)


brand=input("Enter car brand=")
model=input("Enter car model=")
battery=int(input("Enter carging battery="))

e=Electriccar(brand,model,battery)
e.display()
e.car_display()
e.display_electriccar()
e.charging_cost()

    