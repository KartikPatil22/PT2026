class Calculator:
    def __init__(self):
        pass

    def add(self,a,b):
        return a + b

    def sub(self,a,b):
        return a - b

    def mul(self,a,b):
        return a * b

    def div(self,a,b):
        if(b == 0):
            print("Number cannot be divided.")
        return a / b

C1 = Calculator()
print(f'Addition :',C1.add(10,5))
print(f'Subtraction :',C1.sub(10,5)) 
print(f'Multiplication :',C1.mul(10,5))   
print(f'Division :',C1.div(10,5))     

