import random 
secret = random.randint (1, 100) 
while True:
    guess = int(input("Your guess: ")) 
    if guess < secret: print("Too low!")
    elif guess > secret: print("Too high!")
    else: 
        print("correct!")
        break