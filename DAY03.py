# print('hello world')

#Greater no:-
# a = 10
# b= 20
# if(a>b):
#     print('A greater')
# else:
#     print('B greater')

#Eligibility for voting :-
# e = int(input('Enter Age :'))
# Eligibility = 18
# if(e>Eligibility):
#     print('Eligible')
# else:
#     print('Not Eligible')

# min_bal=5000
# balance = 8000
# withdraw_amt = int(input('Enter AMount:'))
# if(withdraw_amt<0):
#     print('Amount cannot be withdrawn')
# elif(withdraw_amt > balance):
#     print('Insufficient Balance')
# elif((balance-withdraw_amt)<min_bal):
#     print('Transaction Unsuccessfull')
# else:
#     print('Transaction Successfull')
#     balance=balance-withdraw_amt
#     print(balance)

# a=int(input('Enter number 1:'))
# b=int(input('Enter number 2:'))
# print("1.Addition\n2.Subtraction\n3.Multiplication\n4.Division")
# op=int(input('Enter operation:'))
# if(op == 1):
#     print(f"Answer:{a+b}")
# elif(op == 2):
#     print(f"Answer:{a-b}")
# elif(op == 3):
#     print(f"Answer:{a*b}")
# else:
#     print(f"Answer:{a/b}")


# balance = 0
# choice = 0

# while choice != 4:
#     print("\n1.Deposit\n2.Withdraw\n3.Show balance\n4.Exit")
#     choice = int(input("Select an option: "))

#     if choice == 1:
#         depo = int(input("Enter the amount to be deposited: "))
#         if depo <= 0:
#             print("Invalid amount")
#         else:
#             balance += depo
#             print(f"Rs{depo} is deposited")

#     elif choice == 2:
#         withdraw = int(input("Enter the amount to withdraw: "))
#         if withdraw <= 0:
#             print("Invalid amount")
#         elif withdraw > balance:
#             print("Insufficient balance")
#         else:
#             balance -= withdraw
#             print(f"Rs{withdraw} is withdrawn")

#     elif choice == 3:
#         print(f"Your balance is Rs{balance}")

#     elif choice == 4:
#         print("Thank you! Goodbye.")

#     else:
#         print("Invalid option, try again")

#Exception Handling
try:
    a=int(input('Enter any number :'))
    result = 100/a
    print(f'Result is {result}')
except ZeroDivisionError:
    print('Enter any number rather than 0.')
except ValueError:
    print('Enter numeric values only.')
except NameError:
    print('Variable is not Declared.')

finally:
    print('In Finally Block ')


