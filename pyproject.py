#Credits & Sources:
#- ASCII / Block Art: [fsymbols]
#- Emojis: [fsymbols]
#if you found any issues executing in the code or have any suggestions contact me 
# via Email: [maabo.ibrahim210@gmail.com]
import random
 
#save ascii in variables
rock_ascii =" ✊"
paper_ascii ="🖐"
scissors_ascii ="🤞"

print('\n Welcome to the Rock,Paper,Scissors game: ')
confirm =input('Press Enter to continue or type (Help) for the rules ')

if confirm.lower() =="help":
    print("""
            RULES
1)You choose and computer chooses
2)Rock smashes Scissors -> Rock win
3)scissors cut Paper -> Scissors win
4)paper covers Rock -> Paper win 

""")
user_choice =input('Enter your choice (rock ,paper,scissor): ') 
if user_choice not in ['rock','paper','scissors']:

    print('Invalid choice. preas run the program again and choice rock, paper, scissors. ')

#Display user choice in ascii
    if user_choice.lower() =="rock":
        print(f"\nYou chose:\n{rock_ascii}")   

    elif user_choice.lower() =="paper":
        print(f"\nYou chose:\n{paper_ascii}")
    else:
        print(f"\nYou chose:\n{scissors_ascii}")

#computer choice
computer_choice = random.choice(["rock","paper","scissors"])

if computer_choice =="rock":
    print(f"Computer choice:\n{rock_ascii}")
elif computer_choice=="paper":
    print(f"Computer choice:\n{paper_ascii}")
else:
    print(f"Computer choice:\n{scissors_ascii}")

#Determine the winer
if user_choice==computer_choice:
    print("It's a tie! 🤝")
elif (
    (user_choice=='rock' and computer_choice =="scissors")
    or
    (user_choice=='paper' and computer_choice =="rock")
    or
    (user_choice=='scissors' and computer_choice =="paper")
    ):
    print(f"You win! 🤘 {user_choice} beats {computer_choice}.")

else:
    print(f"You lose! 👊 {computer_choice} beats {user_choice}.")
