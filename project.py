import random


word = input("Player 1, enter a word: ").lower()


scrambled = "".join(random.sample(word, len(word)))

print("\n" * 50)  

print("===== WORD SCRAMBLE GAME =====")
print("Unscramble this word:")
print(scrambled)

# Player 2 guesses
guess = input("Player 2, enter your answer: ").lower()

if guess == word:
    print("Correct! 🎉")
else:
    print("Wrong!")
    print("The correct word was:", word)