# 🔤 Word Scramble Game

A simple two-player word scramble game played in the terminal. Player 1 enters a secret word, and Player 2 tries to unscramble it.

## How to Play

1. **Player 1** enters any word (kept hidden after input)
2. The word is randomly scrambled and displayed on screen
3. **Player 2** tries to guess the original word
4. The game reveals whether the guess is correct

## Requirements

- Python 3.x (no external libraries needed — uses built-in `random` module)

## Running the Game

```bash
python word_scramble.py
```

## Example

```
Player 1, enter a word: python

===== WORD SCRAMBLE GAME =====
Unscramble this word:
ohnypt

Player 2, enter your answer: python
Correct! 🎉
```

## Notes

- Both inputs are automatically converted to lowercase, so guesses are case-insensitive
- After Player 1 enters the word, 50 blank lines are printed to hide it from Player 2
- The scrambled word may occasionally look identical to the original (due to random chance)
