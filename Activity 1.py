import random
playing=True
num=str(random.randint(0,9))
while playing:
    guess=str(input("Enter your guess= "))
    if num==guess:
        print("You won")
        break
    else:
        print("Try again")
    
    
