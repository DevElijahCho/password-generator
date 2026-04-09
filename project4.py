import random

letters = ['a', 'b', 'c', 'd', 'e', 'f', 'g', 'h', 'i', 'j', 'k', 'l', 'm', 'n', 'o', 'p', 'q', 'r', 's', 't', 'u', 'v', 'w', 'x', 'y', 'z', 'A', 'B', 'C', 'D', 'E', 'F', 'G', 'H', 'I', 'J', 'K', 'L', 'M', 'N', 'O', 'P', 'Q', 'R', 'S', 'T', 'U', 'V', 'W', 'X', 'Y', 'Z']
numbers = ['0', '1', '2', '3', '4', '5', '6', '7', '8', '9']
symbols = ['!', '#', '$', '%', '&', '(', ')', '*', '+']

numOfLetters = int(input("How many letters do you want?"))
numOfNumbers = int(input("How many Numbers do you want?"))
numOfSymbols = int(input("How many Symbols do you want?"))

# Lots of changes, got rid the global variables, best to have an output of each function being able to create in its own scope
# Rephrased the variable names within the scope to avoid confusion with the main variables outside within the main code

def getRandomChar(numOfChar, Char):
  temp_list = []
  for i in range (0, numOfChar):
    randomChar = random.choice(Char)
    temp_list += randomChar
  
  return temp_list
  
# Same here just rephrased the variable names that has its own work in a function for less confusion outside the scope
def shuffle(pd):
  random.shuffle(pd)
  char_Collection = "".join(pd)
  
  return char_Collection

# Since the global variables are out, functioning the three methods without assignment are now empty 
# This is much more organized having the methods in a place where they are assigned to produce outputs that a variable holds
# this also conjoins them together as one list that is also applicable to the finalizedPassword variable that is already created

password = getRandomChar(numOfLetters, letters) + getRandomChar(numOfNumbers, numbers) + getRandomChar(numOfSymbols, symbols)
finalizedPassword = shuffle(password)

print(finalizedPassword)
