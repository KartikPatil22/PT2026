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