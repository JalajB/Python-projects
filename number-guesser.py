import random


user_number = input("Enter a number: ")

if user_number.isdigit():
    user_number = int(user_number)


else:
    print("Please enter a number next time.")
    quit()

random_number = random.randint(1, user_number)
# print(random_number)
user_guessed = 0

while True:
    user_guessed += 1
    user_number = input("Guess the number: ")

    if user_number.isdigit():
        user_number = int(user_number)

    else:
        print("Please enter a number next time.")
        continue

    if user_number == random_number:
        print("YOU WON !!")
        print("You guessed", user_guessed, "times !!")
        quit()

    else:
        print("KEEP GUESSING !!")
