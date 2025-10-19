import random
x  = random.randint(1,10)
guess_number = int(input("Guess a number between 1 and 10: "))

if guess_number == x :
    print("Congratulations! You guessed the correct number:", x)
else:
    print("Sorry , the correct number was : " , x)