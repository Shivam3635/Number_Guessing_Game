import random 

def choose_level():
    #choose level to play
    print("1.Easy -> 10 Attempts")
    print("2.Medium -> 7 Attempts")
    print("3.Hard -> 5 Attempts")

    choice = 0
    while choice not in [1,2,3]:
        try:
            choice = int(input("Enter your choice(1-3): "))
            if choice == 1:
                attempt = 10
            elif choice == 2:
                attempt = 7
            elif choice == 3:
                attempt = 5
            else:
                print("Enter valid choice!")
        except ValueError:
            print("Enter a number between 1 and 3.")
    return attempt


def play_game(attempt,random_number):
    
    #Conditions to validate guessed number by the player
    while attempt > 0:
        #Ask player to guess the number
        try:
            guessed_num = int(input("Guess the number(1-100): "))
        except ValueError:
            print("please enter a number.")
            continue

        if guessed_num < 1 or guessed_num > 100:
            print("Guess between 1 and 100.")
            continue
        elif guessed_num > random_number:
            print("Too large!")
        elif guessed_num < random_number:
            print("Too small!")
        else:
            print("You guessed it Right!")
            break

        attempt -= 1
        print("Attempts Left: ",attempt)
        
    if attempt == 0:
        print("All attempts are finished! Try again.")
        print("The number was: ",random_number)



def main():
    random_number = random.randint(1,100)
    attempt = choose_level()
    play_game(attempt,random_number)

if __name__ == '__main__':
    main()