class Employee:
    def __init__(self,name,emp_id,dept):
        self.name = name
        self.emp_id = emp_id
        self.dept = dept

    def display(self):
            print("Name :",self.name)
            print("Employee ID :",self.emp_id)
            print("Department :",self.dept)

class employeemanagementsystem:
    def __init__(self):
        self.emp_list=[]

    def add_employee(self,name,emp_id,dept):
         employee1 = Employee(name,emp_id,dept)
         self.emp_list.append(employee1)
         return True

    def find_employee(self,emp_id):
        for employee1 in self.emp_list:
            if employee1.emp_id == emp_id:
                employee1.display()
                return employee1


    def display_emp(self):
         for employee1 in self.emp_list:
              employee1.display()

def main():
    system = employeemanagementsystem()
    system.add_employee("K",111,"IT")    
    system.add_employee("A",112,"DS")    
    system.add_employee("R",113,"AI")
    EMP = system.find_employee(int(input("Enter Employee ID :")))    

    # system.display_emp()

if __name__ == "__main__":
    main()




     