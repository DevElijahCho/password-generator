import random

letters = ['a', 'b', 'c', 'd', 'e', 'f', 'g', 'h', 'i', 'j', 'k', 'l', 'm', 'n', 'o', 'p', 'q', 'r', 's', 't', 'u', 'v', 'w', 'x', 'y', 'z', 'A', 'B', 'C', 'D', 'E', 'F', 'G', 'H', 'I', 'J', 'K', 'L', 'M', 'N', 'O', 'P', 'Q', 'R', 'S', 'T', 'U', 'V', 'W', 'X', 'Y', 'Z']
numbers = ['0', '1', '2', '3', '4', '5', '6', '7', '8', '9']
symbols = ['!', '#', '$', '%', '&', '(', ')', '*', '+']

numOfLetters = int(input("How many letters do you want?"))
numOfNumbers = int(input("How many Numbers do you want?"))
numOfSymbols = int(input("How many Symbols do you want?"))

# Global variable still applied here with an empy bucket for the password list.
passWord = []

# No changes much with the getRandomChar function still the same
def getRandomChar(numOfChar, Char, PD):
  for i in range (0, numOfChar):
    randomChar = random.choice(Char)
    PD += randomChar
  
# cleaned up the shuffle method getting rid of unnecessary and ghost code that is not needed.
# got rid of the for loop since combining string characters in a list is more efficient with .join method.
# then still with less code and more organized with the output returning the password in string type.
def shuffle(pd):
  random.shuffle(pd)
  finalPassword = "".join(pd)
  
  return finalPassword

# Still the same with the three methods
getRandomChar(numOfLetters, letters, passWord)
getRandomChar(numOfNumbers, numbers, passWord)
getRandomChar(numOfSymbols, symbols, passWord)
finalizedPassword = shuffle(passWord)

print(finalizedPassword)
