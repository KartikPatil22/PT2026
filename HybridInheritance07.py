#Hybrid Inheritance
class Vehicle():
    def vehical_info(self):
        print("In vehical class")
class Car(Vehicle):
    def car_info(self):
        print("In car class")
class Truck(Car):
    def truck_info(self):
        print("In truck class")
class SportCar(Truck,Vehicle):
    def sport_info(self):
        print("In sportcar class")


sc = SportCar()
sc.sport_info()
sc.car_info()
sc.vehical_info()
sc.truck_info()

