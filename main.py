import random
import string

letters = string.ascii_letters
numbers = string.digits
symbols = string.punctuation

numOfLetters = int(input("How many letters do you want?"))
numOfNumbers = int(input("How many Numbers do you want?"))
numOfSymbols = int(input("How many Symbols do you want?"))

# Not much of a chaange since it most functions are already cleaned and very professional
# Can still change the loop for a different that is within the random methods
# Changed += to an append method for a much more professional and easier to understand approach

def getRandomChar(numOfChar, Char):
  temp_list = []
  for i in range (0, numOfChar):
    temp_list.append(random.choice(Char))
  
  return temp_list
  
def shuffle(pd):
  random.shuffle(pd)
  char_Collection = "".join(pd)
  
  return char_Collection

password = getRandomChar(numOfLetters, letters) + getRandomChar(numOfNumbers, numbers) + getRandomChar(numOfSymbols, symbols)
finalizedPassword = shuffle(password)

# Just added a little message for a better service output
print(f"Here is your Password: {finalizedPassword}")
