import random

letters = ['a', 'b', 'c', 'd', 'e', 'f', 'g', 'h', 'i', 'j', 'k', 'l', 'm', 'n', 'o', 'p', 'q', 'r', 's', 't', 'u', 'v', 'w', 'x', 'y', 'z', 'A', 'B', 'C', 'D', 'E', 'F', 'G', 'H', 'I', 'J', 'K', 'L', 'M', 'N', 'O', 'P', 'Q', 'R', 'S', 'T', 'U', 'V', 'W', 'X', 'Y', 'Z']
numbers = ['0', '1', '2', '3', '4', '5', '6', '7', '8', '9']
symbols = ['!', '#', '$', '%', '&', '(', ')', '*', '+']

numOfLetters = int(input("How many letters do you want?"))
numOfNumbers = int(input("How many Numbers do you want?"))
numOfSymbols = int(input("How many Symbols do you want?"))

# created an empty bucket list for the passWord.
passWord = []

#Created three separated for loops for each type of character.
for i in range (0, numOfLetters):
  randomLetters = random.choice(letters)
  passWord += randomLetters
  
for i in range (0, numOfNumbers):
  randomNumbers = random.choice(numbers)
  passWord += randomNumbers

for i in range (0, numOfSymbols):
  randomSymbols = random.choice(symbols)
  passWord += randomSymbols

# Shuffling the bucket list filled with the three loops of each character type.
random.shuffle(passWord)

# Another Empty String with the process of concatenating each character string in one.
finalPassword = ""

# another loop for joining the characters in the array into a string.
for shuffledPassword in passWord:
  finalPassword += shuffledPassword
  
print(finalPassword)