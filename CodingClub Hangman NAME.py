# Coding Club Hangman Game using random and counter libraries
# From GeeksForGeeks

import random
from collections import Counter

someWords = '''apple monkey banana strawberry orange pineapple'''

someWords = someWords.split(' ')
# Randomly choose a secret word from somewords list
word = random.choice(someWords)

if __name__ == '__main__':
    print("Guess the word! Hint: No hints for you!")

    for i in word:
        #To print empty spaces for letters
        print('_', end=' ')
    print()

    playing = True # List for storing letters guessed
    letterGuessed = ''
    chances = len(word) + 2
    correct = 0
    flag = 0
    try:
        while (chances != 0) and flag == 0:
            print()
            chances -= 1
