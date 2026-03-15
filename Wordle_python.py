import random
def play_again():
    do_you_play = input("Play again? (yes or no) :").upper()
    if do_you_play == "YES":
        wordle()
    elif do_you_play == "NO":
        print("byeee")
    else:
        print("INVALID")
        play_again()
####
def wordle():
 secret_words = [
     "CRANE", "STONE", "LIGHT", "BEACH", "CLOUD", "PLANT", "SWORD", "CHESS", "FLAME", "BLOOD" ,
     "CASTLE", "BRIDGE", "MIRROR", "ROCKET", "FINGER", "JUNGLE", "PLANET", "FROZEN", "BOTTLE", "SILVER" ,
     "CAPTAIN", "LANTERN", "FREEDOM", "NETWORK", "BLANKET", "THUNDER", "CAMPING", "PLAYERS", "DRAGONS", "KITCHEN"

 ]
 wrong = []
 chosen_word = random.choice(secret_words)
 attempts = 10
 ##print(chosen_word)
 print( "The word length is : " + str(len(chosen_word)))
 print("you have " + str(attempts) + " attempts to guess the word")
 guesses = []
 while attempts != 0 :
     if attempts <= 9:
         print("wrong letters you already typed :" + str(wrong[0:]))
     guess = input("\nEnter a guess :").upper()
     guesses.append(guess)
     if len(guess) != len(chosen_word):
          print("INVALID WORD" , end="")
          attempts = attempts + 1
     else:
          #checking
          for i in range(len(chosen_word)):
               if guess[i] == chosen_word[i]:
                    print(guess[i] + "✅ " , end="")
               elif guess[i] in chosen_word :
                    if chosen_word.count(guess[i]) >= guess[0:i+1].count(guess[i]):
                        print(guess[i] + "🟡 " , end="")
                    else:
                        print(guess[i] + "❌ " , end="")
                        if guess[i] not in wrong:
                            wrong.append(guess[i])
               else:
                   print(guess[i] + "❌ " , end="")
                   if guess[i] not in wrong:
                       wrong.append(guess[i])
     attempts = attempts - 1
     print("\nattempts left :" + str(attempts))
     if chosen_word == guess:
        print("You Won!!🥳🥳")
        if attempts == 9:
            print("Rating :  LEGENDARY 🏆")
        elif attempts in range(7 , 9):
            print("Rating :   GREAT 🌟")
        elif attempts in range(5 , 7):
            print("Rating :    GOOD 👍")
        elif attempts in range(2 , 5):
            print("Rating :   AVERAGE 😐")
        elif attempts in range(0 , 2):
            print("Rating :   LUCKY 😅")
        attempts = 0
        play_again()
     elif attempts == 0:
         print("You lost😥😥")
         print("The word is:" + chosen_word)
         play_again()
##
wordle()