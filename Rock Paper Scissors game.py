"""  
WORKFLOW OF PROJECT:
1- Input from user(Rock, Paper, Scissor)
2-Computer choice (Computer will choose randomly not conditionally)
3-Result print

Cases:
A- Rock
Rock - Rock = tie
Rock - Paper = Paper wins
Rock - Scissor = Rock wins

B- Paper
Paper - Paper = tie
Paper - Rock = Paper wins
Paper - Scissor = Scissor wins

C- Scissor
Scissor - Scissor = tie
Scissor - Rock = Rock wins
Scissor - Paper = Scissor wins

"""

import random
item_list = ["Rock","Paper","Scissor"]

user_choice = input("Enterr your move = Rock, Paper, Scissor= ")
comp_choice = random.choice(item_list)

print(f"User Choice = {user_choice}, Computer Choice = {comp_choice}")

if user_choice== comp_choice:
    print("Both chooses same = Match Tie")

elif user_choice=="Rock":
    if comp_choice == "Paper":
        print("Paper covers Rock = Computer wins")
    else:
        print("Rock smashes scissor = You win")
elif user_choice == "Paper":
   if comp_choice == "Scissor":
       print("Scissor cuts the paper = Computer wins")
   else:
       print("Paper covers Rock = You win")
elif user_choice == "Scissor":
    if comp_choice == "Paper":
        print("Scissor cuts Paper = You win")
    else:
        print("Rock smashes Scissor = Computer wins")
      

  