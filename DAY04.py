balance = 0
choice = 0

def with_amt():
    global balance
    withdraw = int(input('Amount to be withdrawn = '))
    if(withdraw < 0):
        print('Invalid Amount')
    elif(withdraw > balance):
        print('Insufficient Balance')
    else:
        balance = balance - withdraw
        print(f'Rs.{withdraw} has withdrawn')

def depo_amt():
    global balance
    deposit = int(input('Amount to be deposited = '))
    if(deposit < 0):
        print('Invalid Amount')
    else:
        balance = balance + deposit
        print(f'Rs.{deposit} has deposited')

def show_balance():
    global balance
    print(f'Rs.{balance} is your balance')

while choice != 4:
    print('------BANK MENU------')
    print('1.Withdraw\n2.Deposit\n3.Show Deposit\n4.Exit')
    try:
        choice = int(input('Enter the choice:'))

        if(choice == 1):
            with_amt()
        elif(choice == 2):
            depo_amt()
        elif(choice == 3):
            show_balance()
        else:
            print('Thank U')

    except ValueError:
        print("Please enter a numeric value.")
