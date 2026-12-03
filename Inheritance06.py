# import math

# class shape:
#     def cal_area():
#         pass
#     def cal_peri():
#         pass

# class Circle(shape):
#     def __init__(self,r):
#         self.r = r

#     def cal_area(self):
#          return math.pi * r * r

#     def cal_peri(self):
#         return 2 * math.pi * r
    
# r = 4
# c1 = Circle(r)

# print(f"Area of Circle:",c1.cal_area())
# print(f"Perimeter of Circle : ",c1.cal_peri())


class Animal :
    def name():
        pass
    def count_legs():
        pass

class Dog(Animal):
    def __init__(self,n,c):
        self.n = n
        self.c = c

    def name(self):
        return self.n

    def count_legs(self):
        return self.c

dog1  = Dog("moti",4)


print("Animal :",dog1.name())
print("Number of Legs :",dog1.count_legs())
        