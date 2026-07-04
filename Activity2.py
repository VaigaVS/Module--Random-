import random
while True:
    user_action=input("Enter a choice(rock,paper,scissors): ")
    possible_actions=["rock","paper","scissors"]
    computer_actions=random.choice(possible_actions)
    print(f"\nYou chose{user_action},computer choice{computer_actions}.\n")
    if user_action==computer_actions:
        print(f"Both the player selected{user_action}.It's a tie!")
    elif user_action=="rock":
        if computer_actions=="scissors":
            print("Rock samshes scissors,Yor won")
        else:
            print("Paper covers stone,You lose")
    elif user_action=="paper":
        if computer_actions=="Scissors":
            print("Scissors cuts paper,You lose")
        else:
            print("Paper coveres rock,Ypu won")
    elif user_action=="scissor":
        if computer_actions=="rock":
            print("You lose")
        else:
            print('You win')
    play_again=(input("play again(y/n)"))
    if play_again!="Y":
        break