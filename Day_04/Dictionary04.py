# student_dict = {
#     "roll.no" : 2,
#     "name" : "ram",
#     "std" : 9,
#     "marks" : 90
# }

# student_dict["marks"] = 100
# print(student_dict)

# # print(student_dict)

# # roll = student_dict["roll.no"]
# # print("Roll No =",roll)

# # roll_get = student_dict.get("roll.no")
# # print("By using get func Roll No =",roll_get)
    
# student_dict["School"] = "Saraswati"
# print(student_dict)

# x = student_dict.keys()
# print(x)

# values = student_dict.values()
# print(values)

# for Student_key in student_dict.keys():
#     print(Student_key)

# for Student_values in student_dict.values():
#     print(Student_values)

emp_dict = {
    "empID" : 101,
    "empName" : "Ram",
    "Salary" : 90000,
    "Experience" : 7, 
    "empDept" :  "IT"
}
print(emp_dict)

emp_dict["jointDt"] = 2025
print(emp_dict)
print('---------------')

Dept = emp_dict.get("empDept")
print(Dept)
print('---------------')

for Keys in emp_dict.keys():
    print(Keys)
print('---------------')

for Values in emp_dict.values():
    print(Values)
print('---------------')