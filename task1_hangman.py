import random

# Game words list
words = ["python", "coding", "intern", "alpha", "program"]
secret_word = random.choice(words)

guessed_letters = []
attempts = 6

print("--- Hangman Game ---")
print("Guess the secret word. Total attempts: 6\n")

while attempts > 0:
    # displaying word state
    display = ""
    for char in secret_word:
        if char in guessed_letters:
            display = display + char + " "
        else:
            display = display + "_ "
            
    print("Word:", display.strip())
    print("Attempts left:", attempts)
    print("Guessed letters:", guessed_letters)
    print("-----------------------------------")
    
    guess = input("Guess a letter: ").lower().strip()
    
    # Validation checks
    if len(guess) != 1 or not guess.isalpha():
        print("Invalid input! Please enter a single letter.")
        print("-----------------------------------")
        continue
        
    if guess in guessed_letters:
        print("You already tried this letter!")
        print("-----------------------------------")
        continue
        
    guessed_letters.append(guess)
    
    # Main logic
    if guess in secret_word:
        print("Correct letter!")
    else:
        print("Wrong guess!")
        attempts = attempts - 1
        
    print("-----------------------------------")
    
    # Check if player won
    win = True
    for char in secret_word:
        if char not in guessed_letters:
            win = False
            
    if win:
        print("Congratulations! You won. The word was:", secret_word)
        break

if attempts == 0:
    print("Game Over! Out of attempts.")
    print("The word was:", secret_word)