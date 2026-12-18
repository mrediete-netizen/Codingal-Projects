secret = 25
choices = 5
while choices > 0:
    guess = int(input("guess a number between 1 and 50: "))
    if guess == secret:
        print('Congrats! You guessed it!')
        break
    else:
        choices = choices - 1
        print("You have", choices, "more guesses!")
print("You finished all of them!")
    

    