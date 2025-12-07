# word game
# each player alternates picking a letter to form a word.

import sys
import time
import random

def input_letter():
    while True:
        letter = input("enter a letter: ").lower()
        print()
        if "i give up" in letter or letter == "?":
            return None
        elif len(letter) != 1:
            print("invalid, must only be one character.")
        elif letter not in "azertyuiopqsdfghjklmwxcvbn":
            print("invalid, must be a letter.")
        else:
            return letter


possibleWords = []
targetWord = ""

def add_letter(wordSoFar):
    global possibleWords
    global targetWord
    i = 0
    while i < len(possibleWords): # find all the words that start with the input, but have more letters after.
        if possibleWords[i].find(wordSoFar) != 0:
            possibleWords.pop(i)
        elif len(possibleWords[i]) == len(wordSoFar):
            possibleWords.pop(i)
        else:
            i += 1

    if len(possibleWords) == 0:
        return None
    
    targetWord = random.choice(possibleWords)
    #print("[debug] target word: " + targetWord)
    return targetWord[len(wordSoFar)]

    


try:
    file = open("word list.txt")
    words = file.read().split("\n")
    file.close()
except:
    print()
    print()
    print("ERROR! Couldn't find 'word list.txt', which is required to play this game")
    time.sleep(10)
    sys.exit()

print("processing list of words, please wait...")
i = 0
while i < len(words):# filter out all words that contain symbols and numbers
    word = words[i]
    valid = True
    for letter in word:
        if letter not in "azertyuiopqsdfghjklmwxcvbn":
            valid = False

    if valid == False:
        words.pop(i)
    else:
        i += 1






print()
print()
print()
print("The Letter Game")
print()
print()
print("Rules:")
print("The player and the computer alternate turns picking a letter, which together must form a word.")

while True:
    possibleWords = words.copy()

    print("done loading")
    print(str(len(words)) + " words initialized.")
    print()
    print()
    print()
    print("You can enter 'I give up' at any time to reveal what word I was thinking of.")
    print()
    print("You start.")
    wordSoFar = input_letter()
    while wordSoFar == None:
        print("You can't give up at the start.")
        wordSoFar = input_letter()

    playing = True
    
    while playing:
        print()
        print()
        print()
        letter = add_letter(wordSoFar)
        if letter == None:
            if wordSoFar in words:
                
                print("I give up, You win")
                print("Your word was: " + wordSoFar)

            else:
                print("That word doesn't exist")
                for i in range (50):
                    print("YOU LOSE!!!!")
            
            playing = False
            print()
            print()
            print("Restarting game:")

        if playing:

            wordSoFar += letter
            print("I chose " + letter)
            print("Word so far: " + wordSoFar)
            print()
            print()
            letter = input_letter()
            if letter != None:
                wordSoFar += letter
            else:
                print()
                print()
                print()
                print("You gave up.")
                print("The word I was thinking of was: " + targetWord)
                if sys.platform.lower() == "darwin": # if running MacOS
                    import os
                    os.system('open dict://"' + targetWord + '"')
                playing = False
                print()
                print()
                print("Restarting game:")
