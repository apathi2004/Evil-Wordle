# Evil Wordle

A command-line implementation of Evil Wordle — a adversarial twist on the classic word game where the program dynamically shifts the secret word after every guess to maximize difficulty. Built with Python, featuring two sorting algorithms and an AI-powered hint system via the Anthropic API.

---

## Project Structure

```
evil_wordle/
├── evil_wordle.py        # Core game logic and main loop
├── ai_hint.py            # Anthropic API integration for hints
├── test_evil_wordle.py   # Unit tests (40+ cases)
├── valid_guesses.txt     # Full word list used during gameplay
├── test_guesses.txt      # Smaller word list used in debug mode
└── README.md
```

---

## How It Works

Unlike standard Wordle, the secret word is never fixed at the start. After each guess, the game groups all remaining candidate words into **word families** based on what feedback pattern they would produce. It then selects the largest, hardest family — meaning the program picks the pattern that keeps the most words alive and gives you the least information. The secret word shifts to stay within that family.

Tiebreakers between families:
1. Largest number of remaining words
2. Highest difficulty score (gray > yellow > green)
3. Lexicographic ordering of the feedback pattern

---

## Features

- **Evil word-family algorithm** — dynamically maximizes difficulty each turn
- **Merge Sort (`fast_sort`)** — used internally to rank word families
- **Quick Sort (`quick_sort`)** — median-of-three pivot, available alongside merge sort
- **Color-coded terminal feedback** — green, yellow, and gray ANSI letter coloring
- **On-screen keyboard** — updates after every guess to track letter states
- **AI hints** — type `hint` at any prompt to get a strategic suggestion powered by Claude (does not cost an attempt)
- **Debug mode** — uses a smaller word list for faster testing

---

## Setup

### Requirements

- Python 3.10+
- `anthropic` Python SDK (only required for AI hints)

### Install dependencies

```bash
pip install anthropic
```

### Set your Anthropic API key

The AI hint feature requires an Anthropic API key set as an environment variable:

```bash
export ANTHROPIC_API_KEY=your_key_here
```

---

## Running the Game

```bash
# Default (6 attempts)
python evil_wordle.py

# Custom number of attempts (must be between 2 and 99)
python evil_wordle.py 10

# Debug mode — uses test_guesses.txt for a smaller word pool
python evil_wordle.py debug

# Custom attempts + debug mode
python evil_wordle.py 8 debug
```

### During gameplay

- Enter any valid 5-letter word as your guess
- Type `hint` to get an AI-powered strategic suggestion (free — no attempt used)
- The color-coded keyboard updates after each guess:
  - **Green** — correct letter, correct position
  - **Yellow** — correct letter, wrong position
  - **Gray** — letter not in the word

---

## Running Tests

```bash
python test_evil_wordle.py
```

To run a specific test class:

```bash
python -m unittest test_evil_wordle.TestFastSort
python -m unittest test_evil_wordle.TestQuickSort
python -m unittest test_evil_wordle.TestGetFeedbackColors
python -m unittest test_evil_wordle.TestKeyboard
python -m unittest test_evil_wordle.TestWordFamily
python -m unittest test_evil_wordle.TestGetFeedback
python -m unittest test_evil_wordle.TestColorWord
python -m unittest test_evil_wordle.TestGetAttemptLabel
```

### Test coverage

| Class | What's tested |
|---|---|
| `TestFastSort` | Empty, single, integers, floats, strings, duplicates, mutation safety |
| `TestQuickSort` | Same cases + agreement with merge sort |
| `TestGetFeedbackColors` | All correct, all wrong, mixed, duplicate letters, result length |
| `TestKeyboard` | Initialization, color priority rules, `__str__` output |
| `TestWordFamily` | Difficulty scoring, `__lt__` tiebreakers, type error handling |
| `TestGetFeedback` | Return shape, word subset validity, single-word pool |
| `TestColorWord` | Single color, list of colors, length mismatch error |
| `TestGetAttemptLabel` | 1st–4th, 11th, 12th, 21st edge cases |

---

## AI Hint System

The hint system is implemented in `ai_hint.py` and calls `claude-opus-4-5` via the Anthropic Messages API. It sends the full guess history (each word + its color feedback) and the current pool of remaining possible words. Claude responds with a 2–3 sentence strategic suggestion — recommending a next guess and briefly explaining the reasoning — without revealing the secret word.

Hints are fetched on demand and do not consume a game attempt.

---

## Authors

**Advaiith Pathi** — UT EID: ap64999  
**Vinay Majjiga** — UT EID: Vrm729  
University of Texas at Austin
