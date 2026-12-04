#Rock-Paper-Scissors
import random

print("--- Rock-Paper-Scissor ---")
play = int(input("Do you want to play?"))
print("1.Yes   2.No")
if(play == 1):
    print("--- Rules ---")
    print("Rock vs Paper --> Paper wins")
    print("Scissor vs Paper --> Scissor wins")
    print("Rock vs Scissor --> Rock wins")
try:
        choice = int(input("choose an option\n1.Rock\n2.Paper\n3.Scissor"))
        if (choice == 1):
            print(f"Your choice : Rock")
        elif (choice == 2):
            print(f"Your choice : Paper")
        elif (choice == 3):
            print(f"Your choice : Scissor")
        else:
            print("Invalid Choice")


        comp_ch = random.randint(1,3)
        if (comp_ch == 1):
            print(f"Your choice : Rock")
        elif (comp_ch== 2):
            print(f"Your choice : Paper")
        else:
            print(f"Your choice : Scissor")


        if((choice == 1 and comp_ch == 3)or(choice == 2 and comp_ch == 1)or(choice == 3 and comp_ch == 2)):
            print("You Win.")
            print("-----Congratulations-----")
        elif((choice == 1 and comp_ch == 1)or(choice == 2 and comp_ch == 2)or(choice == 3 and comp_ch == 3)):
            print("-----Its a Tie-----")
        else:
            print("Computer Wins.")
            print("-----Better Luck Next Time-----")
except ValueError:
    print("Invalid Choice.")
    