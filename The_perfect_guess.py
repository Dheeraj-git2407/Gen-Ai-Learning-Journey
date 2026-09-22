'''We are going to write a program that generates a random number that asks the user to guess it .
if the player guess is higher then the actual number, the program displays "lower number please" similarly if the user 
guess is too low the program prints "Higher number please" when the user guesses the correct number , the program displays the number of guess the player used to arrive at the number.'''

import random
n = random.randint(1,100)
a = -1
guesses = 0
while (a != n):
    a = int(input("Guess The Number from 1 to 100: "))
    if (a > n):
        print("Lower Number Please!!!!!")
        guesses += 1
    elif (a < n):
        print("Higher Number Please!!!!!")
        guesses += 1
    else:
        print(f"You Have guessed the correct number in {guesses} attempts.")
        break
