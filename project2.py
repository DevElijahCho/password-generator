import random

letters = ['a', 'b', 'c', 'd', 'e', 'f', 'g', 'h', 'i', 'j', 'k', 'l', 'm', 'n', 'o', 'p', 'q', 'r', 's', 't', 'u', 'v', 'w', 'x', 'y', 'z', 'A', 'B', 'C', 'D', 'E', 'F', 'G', 'H', 'I', 'J', 'K', 'L', 'M', 'N', 'O', 'P', 'Q', 'R', 'S', 'T', 'U', 'V', 'W', 'X', 'Y', 'Z']
numbers = ['0', '1', '2', '3', '4', '5', '6', '7', '8', '9']
symbols = ['!', '#', '$', '%', '&', '(', ')', '*', '+']

numOfLetters = int(input("How many letters do you want?"))
numOfNumbers = int(input("How many Numbers do you want?"))
numOfSymbols = int(input("How many Symbols do you want?"))

# Global variable of password empty bucket list still in place
passWord = []

# Created a function applying the DRY METHOD to get rid of repeating code.
# Also included the empty bucket list in the parameter for a more organized code, even if a list can be used as a global variable
def getRandomChar(numOfChar, Char, PD):

  for i in range (0, numOfChar):
    randomChar = random.choice(Char)
    PD += randomChar

# Also did a function on the shuffle to have its own method and less messy, with an output.
# finalPassword is now a function scope since a global variable is not suitable when it comes to strings.
# It is also best to have its own temporary placeholder or bucket that will be the output of the function.

def shuffle():
  finalPassword = ""
  random.shuffle(passWord)
  for shuffledPassword in passWord:
    finalPassword += shuffledPassword
  
  return finalPassword
# now instead of 3 loops, we have 3 functions that produces the same with less space and more organized.

getRandomChar(numOfLetters, letters, passWord)
getRandomChar(numOfNumbers, numbers, passWord)
getRandomChar(numOfSymbols, symbols, passWord)

# Also creating the global variable placeholder for the output of our shuffle method.
finalizedPassword = shuffle()

print(finalizedPassword)
