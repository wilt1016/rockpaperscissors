import random
import os

score = 0
computer_score = 0

while True:
    rounds_played = 0
    
    while rounds_played < 3:
        os.system("clear")
        
        print(f"Rock Paper Scissors---Your Score: {score} | computer score: {computer_score}")
        print(f"round {rounds_played + 1} out of 3") 
        
        choices = ["rock", "paper", "scissors"]
        
        computer_choice = random.choice(choices)
        
        user_choice = input("rock, paper or scissors?(or 'quit' to exit) ")
        
        if user_choice == "quit":
            break
            
        if user_choice == "rock" and computer_choice == "scissors":
            print(f"You chose {user_choice} and the computer chose {computer_choice}")
            print("you win!")
            score += 1
            
        elif user_choice == "paper" and computer_choice == "rock":
            print(f"You chose {user_choice} and the computer chose {computer_choice}")
            print("you win!")
            score += 1
        
        elif user_choice == "scissors" and computer_choice == "paper":
            print(f"You chose {user_choice} and the computer chose {computer_choice}")
            print("you win!")
            score += 1
            
        elif user_choice == computer_choice:
            print(f"You chose {user_choice} and the computer chose {computer_choice}")
            print("its a tie!")   
            
        else:
            print(f"You chose {user_choice} and the computer chose {computer_choice}")
            print("you lost!")
            computer_score += 1
            
        rounds_played += 1
        
        if rounds_played < 3:
            input("press enter to continue...")
            
    print(f"\nFinal Score - You: {score} | Computer: {computer_score}")
    
    if score > computer_score:
        print("you won the game!")
        
    elif score < computer_score:
        print("you lost the game")
    else:
        print("its a tie")
            
    play_again = input("Do you want to play again? (yes/no): ")
        
    if play_again.lower() != "yes":
        print("Thanks for playing!")
        break
    else:
        score = 0
        computer_score = 0