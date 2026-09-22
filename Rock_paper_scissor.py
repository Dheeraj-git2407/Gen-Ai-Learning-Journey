import random
computer = random.choice(["rock", "paper", "scissors"])
you = input("enter your choice (rock, paper, scissors): ")
print(f"you chose: {you} and computer chose: {computer}")
if you == computer:
    print("Its a draw.....")
elif you == "rock" and computer == "scissors":
    print("you win.....")
elif you == "paper" and computer == "rock":
    print("you win.....")
elif you == "scissors" and computer == "paper":
    print("you win......")
else:
    print("computer wins")