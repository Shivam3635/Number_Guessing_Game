import random 

#Generate a random number between 1 to 100
random_number = random.randint(1,100)

#choose level to play
print("1.Easy -> 10 Attempts")
print("2.Medium -> 7 Attempts")
print("3.Hard -> 5 Attempts")

choice = 0
while choice != 1 or choice != 2 or choice != 3:
   
    choice = int(input("Enter your choice(1-3): "))

    if choice == 1:
        attempt = 10
        break
    elif choice == 2:
        attempt = 7
        break
    elif choice == 3:
        attempt = 5
        break
    else:
        print("Enter valid choice!")

#Conditions to validate guessed number by the player
while attempt != 0:
    #Ask player to guess the number
    guessed_num = int(input("Guess the number(1-100): "))

    if guessed_num > random_number:
        print("Too large!")
        attempt -= 1
        print('Attempts Left: ',attempt)
    elif guessed_num < random_number:
        print("Too small!")
        attempt -= 1
        print("Attempts Left: ",attempt)
    else:
        print("You guessed it Right!")
        break
if attempt == 0:
    print("All attempts are finished! Try again.")
    print("The number was: ",random_number)

if '__name__' == '__main__':
    main()