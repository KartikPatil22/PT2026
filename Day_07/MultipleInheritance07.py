class Person :
    def get_person_info(self,name,age):
        print("Inside Person Class")
        print("Name : ",name , "Age : ",age)

class Company(Person):
    def get_company_info(self, c_name, location):
        print("Inside Company Class")
        print("Company name : ",c_name ,"Location : ",location )

class Employee(Company):
    def get_employee_info(self, salary, skill):
        print("Inside Employee Class")
        print("Salary : ",salary , "Skill: ",skill)

kartik = Employee()

kartik.get_person_info("Kartik",20)
kartik.get_company_info("Wipro","Andheri")
kartik.get_employee_info(50000,"Nothing")