class Student:
    def __init__(self,name,roll_no,marks):
        self.name = name
        self.roll_no = roll_no
        self.marks = marks

    def display(self):
        print("Name :",self.name)
        print("Roll No :",self.roll_no)
        print("Marks :",self.marks)

class studentmanagementsystem :
    def __init__(self):
        self.student_list=[]

    def add_student(self,name,roll_no,marks):
        student1 = Student(name,roll_no,marks)
        self.student_list.append(student1)
        return True

    def display_students(self):
        # if not self.students:
            # print("No records found")
            # return
        for student1 in self.student_list:
            student1.display()

    def find_student(self,roll_no):
        for student in self.student_list:
            if student.roll_no == roll_no:
                student.display()
                return student
            
            

def main():
    system = studentmanagementsystem()
    system.add_student(1,50,34)
    system.add_student(2,40,35)
    system.add_student(3,60,24)
    system.find_student(60)
    # system.display_students()

if __name__ == "__main__":
    main()


