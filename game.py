import random
number = random.randint(1,100)
print("Guess a number 1-100!")
guess = input("Guess: ")
for i in range(5):
    if guess == number:
        print("You win!")
        quit()
    else:
        if guess > number:
            print("Your number should be higher!")
        elif guess < number:
            print("Your number should be lower!")
print("You lose!")
quit()