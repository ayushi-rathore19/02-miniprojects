"""
point:
user input
computer choice
print 

case 1:
rock = rock = tie
rock = paper = paper win
rock = o = rock win

case 2:
paper = paper
paper = rock = paper
paper = o = o 

case 3:
o = o
o = paper = o
o = rock = rock


"""

# we use random module
import random

# create a list and store an elements
item_list = ["paper","rock","scissor"]

# input by user 
user = input("enter your choice : rock , paper, scissor = ")

# random choice means randomly use fun 
computer = random.choice(item_list)

print(f"user_choice = {user} , computer_choice = {computer}")

if user == computer:
    print(" both choses same ,game is tie")

elif user == "rock":
    if computer == "paper":
        print("paper cover rock = computer is win ")
    else:
        print("rock  smashes scissor , you win ")


elif user == "paper":
    if computer =="rock":
        print("user is win ")
    else:
        print('computer is win')

elif user == "scissor":
    if computer == "paper":
        print("user is win ")
    else:
        print("compur is win")        

    
