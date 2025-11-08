# main.py
import random
import time
# hints=1 if your number is within 10 of the secret number, it will tell you, not using a hint, hints will tell you if your number is greater or less than a the secret number you guess, or if the secret number is even or odd, at the end it will tell you much time you took and how many guesses you took.
difference=0
tries=0
input("Welcome to Number Guesser! You have to guess a randomly generated number between 1-100. \n \nIf your number is within 10 of the generated number,   the game will notify you. You can choose to use a hint from the options.\n\n There are two different hints. The first hint will    tell you if your guess is greater than or less than the generated number.\n\n The second hint will tell you if the generated number is even or odd. \n \n When you win, the game will tell you how much time you took, and how many guesses you took. \n \nPress Enter to begin! ")
time.sleep(0.26)

print("\nReady....\n")
time.sleep(1)
print("Set....\n")
time.sleep(1)
print("Go! \n")
guessed=set()
generatednumber=random.randint(1,100)

starttime=time.time()
while True:
  print()
  print("OPTIONS")
  print("What would you like to do? ")
  print("G. Guess")
  print("E. Exit")
  print("H. Hint")
  answer=input("Type in the letter here: ")
  print()
  if answer=='G':
    userGuess=int(input("What do you think the number is? "))
    tries=tries+1
    print()
    guessed.add(userGuess)
    print("These are your guesses: " + str(guessed))
    print()
    #print("Your guess was not correct.")
    difference=abs(generatednumber-userGuess)
    if userGuess==generatednumber:
      print("You win!")
      endtime=time.time()
      elapsed = endtime-starttime
      print("You took" " " + str(elapsed)+ " seconds.")
      if tries==1:
        print("You took" " " + str(tries)+ " guess.")
      else:
        print("You took" " " + str(tries)+ " guesses.")
      break
    if difference<11:
      print("Your number is within 10 of the generated number.")
    if userGuess!=generatednumber:
      print("Your guess was not correct.")
    
  elif answer=='E':
    break
  elif answer=='H':
    hints=input("HINTS \n L. Guess a number, and know if it is greater or less  than the generated number.\n E. Know if the generated number is even or odd.\n Which hint would you like to use? :  ")
    if hints=='L':
      print()
      userGuess=int(input("Guess a number: "))
      guessed.add(userGuess)
      tries=tries+1
      difference=abs(generatednumber-userGuess)
      if userGuess>generatednumber:
        print()
        print("These are your guesses: " + str(guessed))
        print()
        print("The generated number was less than your guess.")
        print()
        print("Your guess was not correct.")
        if difference<11:
          print("Your number is within 10 of the generated number.")

       
      
      elif userGuess<generatednumber:
        print()
        print("These are your guesses: " + str(guessed))
        print()
        print("The generated number was greater than your guess.")
        print()
        print("Your guess was not correct.")
        if difference<11:
          print("Your number is within 10 of the generated number.")
    
      else:
        print("You win!")
        endtime=time.time()
        elapsed = endtime-starttime
        print("You took" " " + str(elapsed)+ " seconds.")
        if tries==1:
          print("You took" " " + str(tries)+ " guess.")
        else:
          print("You took" " " + str(tries)+ " guesses.")
        break
        
    elif hints=='E':
      if generatednumber%2==0:
        print()
        print("The generated number is an even number.")
      else:
        print()
        print("The generated number is an odd number.")
#say these are your guesses in the hints, say your guess is not correct.
#within 10 of generated number in hints
#don't say your guess is not correct when you win