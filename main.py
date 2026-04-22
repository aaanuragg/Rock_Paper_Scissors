import random

def play_on(): 
    username = input("Enter your Username here : ")
    game_list = ["Rock", "Paper", "Scissors"]
    while True :
        username = input("Enter your Username here : ")
        game_list = ["Rock", "Paper", "Scissors"]

        user_choice = input("Choose your choice: ").capitalize()
        random_choice = random.choice(game_list)

        print(f"Your choice = {user_choice}, Computer choice = {random_choice}")
        if user_choice == random_choice:
            print("Opps!! Game Tie")
        elif user_choice == "Rock" and random_choice == "Scissors":
            print(f"{username} wins")
        elif user_choice == "Rock" and random_choice == "Paper":
            print("Computer Wins")
        elif user_choice == "Paper" and random_choice == "Rock":
            print(f"{username} wins")
        elif user_choice == "Paper" and random_choice == "Scissors":
            print("Computer Wins")
        elif user_choice == "Scissors" and random_choice == "Paper":
            print(f"{username} wins")
        elif user_choice == "Scissors" and random_choice == "Rock":
            print("Computer Wins")
        else:
            print("Invalid choice")

play_on()