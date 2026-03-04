import random as r 

# These variables are used to compute over user wins, app wins, and draws
appwins =0
userwins =0
draws =0

# This function get the apps choice
def get_app_choice():
    # app choses from a list
    choicelist = ["Rock","Paper","Scissors"]
    # store app's random choice in ariable called app choice
    app_choice = r.choice(choicelist)
    return app_choice


# this function gets the user choice
def get_user_choice():
    # use the input BIF get user's choice
    while True:
        user_choice = input("Rock, paper or scissors?: ").strip().capitalize()
        # validate the user entry to conform to what is in the list
        if user_choice not in ["Rock", "Paper","Scissors"]:
            print(f"{user_choice} is not a valid entry.")
            continue
        else:
            return user_choice

# This function compares user and app choices and determine who won
def determine_winner(userchoice, appchoice):
    # set the logic and who won and print a comment
    global appwins, userwins, draws

    if userchoice == appchoice:
        print(f"It's a draw! We both chose {appchoice}")
        draws +=1
    elif(
        userchoice == "Rock" and appchoice == "Scissors" or
        userchoice == "Paper" and appchoice == "Rock" or
        userchoice == "Scissors" and appchoice == "Paper"
    ):
        print(f"You won. you chose {userchoice} and I chose {appchoice}")
        userwins += 1
    else:
        print(f"I won. you chose {userchoice} and I chose {appchoice}.")
        appwins += 1



 # This app plays the game, it initializes the user name, and calls the first three functions.
def play():
    playname = input("Enter a name: ")
    print(f"Hello,{playname}. Welcome to the game.")
    print("/"*50)

    # it begins to play the game

    while True:
        global appwins, userwins, draws
        appwins =0
        userwins =0
        draws =0

         #set game rounds
        rounds = int(input("How many rounds are you playing?: "))
        if(rounds <2 or rounds >10):
            print(f"Sorry you cannot plays {rounds} rounds. Min: 2, Max: 10 allowed")
            continue
        else:
            # while True:
                for round in range(rounds):
                    appchoice  = get_app_choice()
                    userchoice = get_user_choice()
                    result = determine_winner(userchoice, appchoice)
                    # print(result)
                if userwins == appwins:
                    print(f"it is a draw. we both scored {userwins}.")
                elif userwins > appwins:
                    print(f"You won. Your overall score is: {userwins}\nMy overall score: {appwins}\nNumbers of draws: {draws}")
                else:
                    print(f"I won. Your overall score is: {userwins}\nMy overall score: {appwins}\nNumbers of draws: {draws}")
                playagain = input("Would you like to play again?: ").strip().lower()
                if playagain == 'yes':
                    continue
                else:
                    print(f"Bye {playname}, Thanks for playing.")
                    break
            


if __name__ =='__main__':
    play()