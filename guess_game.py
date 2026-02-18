import random
secret_number = random.randint (1,100)
attempts = 0
max_attempts=5
guess = ""
print ()
print ("im thinking of a number between 1-100")
print ()
while guess != secret_number and attempts < max_attempts:
    try :   
        guess = int(input("what is your guess?"))
        if guess < 1 or guess > 100:
            print ("❌ please enter a number between 1 and 100")
            print ()
            continue
    except ValueError:
        print ("❌ please enter a valid number")
        print ()
        continue
    # increment attempts after validating input
    attempts += 1 
    print (f" attempt {attempts} of {max_attempts}")
    if guess < secret_number:
        print ("⬇️ too low, try again")
        print ()
    elif guess> secret_number: 
        print ("⬆️ too high, try again")
        print ()
    else: 
        print (f"🎉you got it in, {attempts} guesses HOORAYYYYYY")
        print ()
        break
if guess != secret_number:
    print (f"❌ sorry out of tries, the number was{secret_number}")
    
    play_again = input("do you want to play again? (yes/no):").lower()
    if play_again != "yes":
        print("Thanks for playing 😎!")
        
    
