class Vehicle :
    def get_vehicle_info(self):
        print("Inside Vehicle Class")

class Car(Vehicle):
    def get_car_info(self):
        print("Inside Car Class")

class SportsCar(Car):
    def get_sportscar_info(self):
        print("Inside Sportscar Class")

c_car = SportsCar()

c_car.get_vehicle_info()
c_car.get_car_info()
c_car.get_sportscar_info()



#Another Example
class Mother :
    def get_mother_info(self):
        print("Inside Mother Class")

class Father(Mother):
    def get_father_info(self):
        print("Inside Father Class")

class Child(Father):
    def get_child_info(self):
        print("Inside Child Class")

c_child = Child()

c_child.get_mother_info()
c_child.get_father_info()
c_child.get_child_info()