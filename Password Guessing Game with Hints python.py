
import random
easy_words = ["cat", "dog", "sun", "book", "tree"]
medium_words = ["python", "guitar", "flower", "mountain", "ocean"]
hard_words = ["algorithm", "encyclopedia", "philosophy", "architecture", "psychology"]
print("Welcome to the Password Guessing Game!")
print("choose a difficulty level: easy, medium, hard")
level = input("Enter difficulty level: ").lower()
if level=="easy":
    word = random.choice(easy_words)
elif level == "medium":
    word = random.choice(medium_words)
elif level == "hard":
    word = random.choice(hard_words)
else:
    print("Invalid difficulty level. Defaulting to easy.")
    
    word = random.choice(easy_words)
    
attempts = 0
print("\n guess the word! You can ask for hints by typing 'hint'.")
while True:
    guess = input("Enter your guess: ").lower()
    attempts += 1
    
    if guess == word:
        print(f"Congratulations! You've guessed the word '{word}' in {attempts} attempts!")
        break
    hint = ""
    for i in range(len(word)):
        if i<len(guess)and guess[i]==word[i]:
            hint += guess[i]
        else:
            hint += "_"
    print(f"Hint: {hint}")
    
print("Thanks for playing the Password Guessing Game!")
