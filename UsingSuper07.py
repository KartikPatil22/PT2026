class Company :
    def get_company_name(self):
        print("In parent class company")
        return 'Google'
class Employee(Company):
    def info(self):
        com_name = super().get_company_name()
        print("Employee belongs to ",com_name)

emp = Employee()
emp.info()

# emp.get_company_name()