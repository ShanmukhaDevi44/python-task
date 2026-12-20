import random
words = ["python", "java", "apple", "mango", "tiger"]
word = random.choice(words)
guessed = []
wrong_guesses = 0
print("Welcome to Hangman Game!")
while wrong_guesses < 6:
    guess = input("\nEnter a letter: ").lower()    
    if len(guess) != 1 or not guess.isalpha():
        print("Enter only one letter!")
        continue
    if guess in guessed:
        print("Already guessed! Try another letter.")
        continue
    if guess in word:
        print("Correct guess!")
        guessed.append(guess)
    else:
        wrong_guesses += 1
        print("Wrong guess!")
    for i in word:
        if i in guessed:
            print(i, end=" ")
        else:
            print("_", end=" ")
    print("\nRemaining chances:", 6 - wrong_guesses)
    if all(letter in guessed for letter in word):
        print("Congratulations! You won!")
        break
if wrong_guesses == 6:
    print("Game Over!")
    print("The word was:", word)
    
#output   
# Welcome to Hangman Game!

# Enter a letter: p
# Wrong guess!
# _ _ _ _ _ 
# Remaining chances: 5

# Enter a letter: j
# Wrong guess!
# _ _ _ _ _ 
# Remaining chances: 4

# Enter a letter: a
# Correct guess!
# _ a _ _ _ 
# Remaining chances: 4

# Enter a letter: m
# Correct guess!
# m a _ _ _ 
# Remaining chances: 4

# Enter a letter: n
# Correct guess!
# m a n _ _ 
# Remaining chances: 4

# Enter a letter: g
# Correct guess!
# m a n g _ 
# Remaining chances: 4

# Enter a letter: o
# Correct guess!
# m a n g o 
# Remaining chances: 4
# Congratulations! You won!
