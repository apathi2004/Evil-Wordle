"""
Student information for this assignment:

On my/our honor, Advaiith Pathi and Vinay Majjiga, this programming assignment
is my own work and I have not provided this code to any other student.

UT EID 1: ap64999
UT EID 2: Vrm729
"""

import random
import sys

from ai_hint import get_ai_hint

# ANSI escape codes for text color
CORRECT_COLOR = "\033[3;1;102m"
WRONG_SPOT_COLOR = "\033[3;1;90;103m"
NOT_IN_WORD_COLOR = "\033[3;1m"
NO_COLOR = "\033[0m"
BOLD_COLOR = "\033[1m"

NUM_LETTERS = 5
INVALID_INPUT = "Bad input detected. Please try again."


# ---------------------------------------------------------------------------
# Keyboard
# ---------------------------------------------------------------------------

class Keyboard:
    """
    Displays and updates a text-based keyboard printed after every guess.

    Instance Variables:
        rows: A tuple of strings, each representing a keyboard row.
        colors: A dict mapping each letter to its current feedback color.
    """

    def __init__(self):
        self.rows = ("qwertyuiop", "asdfghjkl", "zxcvbnm")
        self.colors = {letter: NO_COLOR for letter in "qwertyuiopasdfghjklzxcvbnm"}

    def update(self, feedback_colors, guessed_word):
        """
        Updates keyboard letter colors based on guess feedback.

        pre:
            feedback_colors: list/tuple of ANSI codes, len == len(guessed_word).
            guessed_word: string of characters that was guessed.
        post: None
        """
        for i in range(len(feedback_colors)):
            if feedback_colors[i] == CORRECT_COLOR:
                self.colors[guessed_word[i]] = CORRECT_COLOR
            elif feedback_colors[i] == WRONG_SPOT_COLOR:
                if self.colors[guessed_word[i]] != CORRECT_COLOR:
                    self.colors[guessed_word[i]] = WRONG_SPOT_COLOR
            elif feedback_colors[i] == NOT_IN_WORD_COLOR:
                if self.colors[guessed_word[i]] == NO_COLOR:
                    self.colors[guessed_word[i]] = NOT_IN_WORD_COLOR

    def __str__(self):
        out_put = ""
        for word in range(len(self.rows[0])):
            if word != len(self.rows[0]) - 1:
                out_put += f"{color_word(self.colors[self.rows[0][word]], self.rows[0][word])} "
            else:
                out_put += f"{color_word(self.colors[self.rows[0][word]], self.rows[0][word])}"
        out_put += "\n" + " "
        for letter in range(len(self.rows[1])):
            if letter != len(self.rows[1]) - 1:
                out_put += f"{color_word(self.colors[self.rows[1][letter]], self.rows[1][letter])} "
            else:
                out_put += f"{color_word(self.colors[self.rows[1][letter]], self.rows[1][letter])}"
        out_put += "\n" + "   "
        for alpha in range(len(self.rows[2])):
            if alpha != len(self.rows[2]) - 1:
                out_put += f"{color_word(self.colors[self.rows[2][alpha]], self.rows[2][alpha])} "
            else:
                out_put += f"{color_word(self.colors[self.rows[2][alpha]], self.rows[2][alpha])}"
        return out_put


# ---------------------------------------------------------------------------
# WordFamily
# ---------------------------------------------------------------------------

class WordFamily:
    """
    A group of words sharing a specific feedback pattern.

    Class Variables:
        COLOR_DIFFICULTY: Maps color codes to numeric difficulty levels.

    Instance Variables:
        feedback_colors: Tuple of ANSI codes for this family's pattern.
        words: List of words belonging to this family.
        difficulty: Cumulative difficulty score.
    """

    COLOR_DIFFICULTY = {CORRECT_COLOR: 0, WRONG_SPOT_COLOR: 1, NOT_IN_WORD_COLOR: 2}

    def __init__(self, feedback_colors, words):
        self.feedback_colors = feedback_colors
        self.words = words
        self.difficulty = 0
        for color in self.feedback_colors:
            if color is WRONG_SPOT_COLOR:
                self.difficulty += 1
            elif color is NOT_IN_WORD_COLOR:
                self.difficulty += 2

    def __lt__(self, other):
        if not isinstance(other, WordFamily):
            raise NotImplementedError("< operator only valid for WordFamily comparisons.")
        if len(self.words) > len(other.words):
            return True
        elif len(self.words) == len(other.words) and self.difficulty > other.difficulty:
            return True
        elif len(self.words) == len(other.words) and self.difficulty == other.difficulty:
            return self.words[0] < other.words[0]
        return False

    # DO NOT change this method.
    def __str__(self):
        return (
            f"({len(self.words)}, {self.difficulty}, "
            f"{color_word(self.feedback_colors, ['░'] * 5)})"
        )

    # DO NOT change this method.
    def __repr__(self):
        return str(self)


# ---------------------------------------------------------------------------
# Utility functions
# ---------------------------------------------------------------------------

# DO NOT change this function
def print_explanation(attempts):
    """Prints the 'how to play' instructions."""
    print("Welcome to Command Line Evil Wordle!")
    print()
    print("".join([BOLD_COLOR + letter + NO_COLOR for letter in "How To Play"]))
    print(f"Guess the secret word in {attempts} tries.")
    print("Each guess must be a valid 5-letter word.")
    print("The color of the letters will change to show")
    print("how close your guess was.")
    print()
    print("Examples:")
    print(CORRECT_COLOR + "w" + NO_COLOR, end="")
    print("".join([NOT_IN_WORD_COLOR + letter + NO_COLOR for letter in "eary"]))
    print(BOLD_COLOR + "w" + NO_COLOR, end=" ")
    print("is in the word and in the correct spot.")
    print(NOT_IN_WORD_COLOR + "p" + NO_COLOR, end="")
    print(WRONG_SPOT_COLOR + "i" + NO_COLOR, end="")
    print("".join([NOT_IN_WORD_COLOR + letter + NO_COLOR for letter in "lls"]))
    print(BOLD_COLOR + "i" + NO_COLOR, end=" ")
    print("is in the word but in the wrong spot.")
    print("".join([NOT_IN_WORD_COLOR + letter + NO_COLOR for letter in "vague"]))
    print(BOLD_COLOR + "u" + NO_COLOR, end=" ")
    print("is not in the word in any spot.")
    print()
    print(
        f"{BOLD_COLOR}Tip:{NO_COLOR} Type 'hint' at any guess prompt "
        "to get an AI-powered strategic hint!"
    )
    print()


# DO NOT change this function
def color_word(colors, word):
    """Colors each character in word with its corresponding ANSI color."""
    if isinstance(colors, str):
        colors = [colors]
    assert len(colors) == len(word), "The length of colors and word do not match."
    colored_word = [None] * len(word)
    for i, character in enumerate(word):
        colored_word[i] = f"{colors[i]}{character}{NO_COLOR}"
    return "".join(colored_word)


# DO NOT change this function
def get_attempt_label(attempt_number):
    """Returns an ordinal label for attempt_number (e.g. '1st', '2nd')."""
    if 11 <= attempt_number <= 12:
        suffix = "th"
    else:
        suffix = {1: "st", 2: "nd", 3: "rd"}.get(attempt_number % 10, "th")
    return f"{attempt_number}{suffix}"


# DO NOT change this function
def prepare_game():
    """
    Reads CLI args and loads the valid word list.

    post: Returns (attempts, valid_words) or raises ValueError on bad input.
    """
    valid_words_file_name = "valid_guesses.txt"

    if len(sys.argv) > 3:
        raise ValueError()
    if sys.argv[-1] == "debug":
        valid_words_file_name = "test_guesses.txt"
        sys.argv.pop()

    if len(sys.argv) == 1:
        attempts = 6
    elif sys.argv[1].isnumeric():
        attempts = int(sys.argv[1])
        if not 1 < attempts < 100:
            raise ValueError()
    else:
        raise ValueError()

    with open(valid_words_file_name, "r", encoding="ascii") as valid_words:
        valid_words = [word.rstrip() for word in valid_words.readlines()]

    return attempts, valid_words


# ---------------------------------------------------------------------------
# Sorting — MergeSort (fast_sort) + QuickSort (quick_sort)
# ---------------------------------------------------------------------------

def fast_sort(lst):
    """
    Sorts a list in ascending order using Merge Sort.

    Works with WordFamily, integers, floats, and strings.

    pre:  lst — a list of comparable elements.
    post: Returns a new sorted list; original is not mutated.
    """
    if len(lst) <= 1:
        return lst
    mid = len(lst) // 2
    left = fast_sort(lst[:mid])
    right = fast_sort(lst[mid:])
    sorted_lst = []
    i = j = 0
    while i < len(left) and j < len(right):
        if left[i] < right[j]:
            sorted_lst.append(left[i])
            i += 1
        else:
            sorted_lst.append(right[j])
            j += 1
    sorted_lst.extend(left[i:])
    sorted_lst.extend(right[j:])
    return sorted_lst


def quick_sort(lst):
    """
    Sorts a list in ascending order using Quick Sort (median-of-three pivot).

    Works with WordFamily, integers, floats, and strings.

    pre:  lst — a list of comparable elements.
    post: Returns a new sorted list; original is not mutated.
    """
    if len(lst) <= 1:
        return lst
    mid = len(lst) // 2
    pivot = sorted([lst[0], lst[mid], lst[-1]])[1]
    less = [x for x in lst if x < pivot]
    equal = [x for x in lst if x == pivot]
    greater = [x for x in lst if not (x < pivot) and x != pivot]
    return quick_sort(less) + equal + quick_sort(greater)


# ---------------------------------------------------------------------------
# Core game logic
# ---------------------------------------------------------------------------

def get_feedback_colors(secret_word, guessed_word):
    """
    Generates per-letter color feedback for a guess against a secret word.

    pre:
        secret_word: exactly 5 lowercase alphabetic characters.
        guessed_word: exactly 5 lowercase alphabetic characters.
    post: Returns a list of 5 ANSI color codes.
    """
    feedback = [None] * NUM_LETTERS
    secret_list = list(secret_word)

    for i in range(NUM_LETTERS):
        if secret_word[i] == guessed_word[i]:
            feedback[i] = CORRECT_COLOR
            secret_list.remove(secret_word[i])

    for j in range(NUM_LETTERS):
        if (
            secret_word[j] != guessed_word[j]
            and guessed_word[j] in secret_list
            and feedback[j] is None
        ):
            feedback[j] = WRONG_SPOT_COLOR
            secret_list.remove(guessed_word[j])
        elif feedback[j] is None:
            feedback[j] = NOT_IN_WORD_COLOR

    return feedback


def get_feedback(remaining_secret_words, guessed_word):
    """
    Selects the hardest word family and returns its feedback colors + word pool.

    Tiebreakers: (1) most words, (2) highest difficulty, (3) lexicographic order.

    pre:
        remaining_secret_words: non-empty list of candidate secret words.
        guessed_word: exactly 5 lowercase alphabetic characters.
    post: Returns (feedback_colors, new_remaining_secret_words).
    """
    word_family: dict[tuple, list[str]] = {}
    for word in remaining_secret_words:
        key = tuple(get_feedback_colors(word, guessed_word))
        word_family.setdefault(key, []).append(word)

    families = [WordFamily(k, v) for k, v in word_family.items()]
    hardest = fast_sort(families)[0]
    return list(hardest.feedback_colors), hardest.words


# ---------------------------------------------------------------------------
# Main game loop
# ---------------------------------------------------------------------------

def main():
    """
    Main game loop. Type 'hint' at any prompt for an AI hint (no attempt used).
    """
    try:
        valid = prepare_game()
    except ValueError:
        print(INVALID_INPUT)
        return

    attempts, valid_guesses = valid
    secret_words = valid_guesses

    print_explanation(attempts)

    keyboard = Keyboard()
    attempt = 1
    guesses_so_far: list[tuple[str, list]] = []

    while attempt <= attempts:
        attempt_number_string = get_attempt_label(attempt)
        prompt = f"Enter your {attempt_number_string} guess: "
        guess = input(prompt)

        if not sys.stdin.isatty():
            print(guess)

        # AI hint — does not consume an attempt
        if guess.strip().lower() == "hint":
            print("\nFetching AI hint, please wait…")
            try:
                hint = get_ai_hint(guesses_so_far, secret_words)
                print(f"{BOLD_COLOR}AI Hint:{NO_COLOR} {hint}\n")
            except Exception as exc:  # noqa: BLE001
                print(f"(Could not fetch hint: {exc})\n")
            continue

        if guess not in valid_guesses:
            print(INVALID_INPUT)
            continue

        feedback_colors, secret_words = get_feedback(secret_words, guess)
        guesses_so_far.append((guess, feedback_colors))

        feedback = color_word(feedback_colors, guess)
        print(" " * (len(prompt) - 1), feedback)

        keyboard.update(feedback_colors, guess)
        print(keyboard)
        print()

        if len(secret_words) == 1 and guess == secret_words[0]:
            print("Congratulations! ", end="")
            print("You guessed the word '" + feedback + "' correctly.")
            break

        attempt += 1

    if attempt > attempts:
        random.seed(0)
        secret_words = fast_sort(secret_words)
        random.seed(0)
        secret_word = random.choice(secret_words)
        formatted_secret_word = "".join(
            [CORRECT_COLOR + c + NO_COLOR for c in secret_word]
        )
        print("Sorry, you've run out of attempts. The correct word was ", end="")
        print("'" + formatted_secret_word + "'.")


# DO NOT change these lines
if __name__ == "__main__":
    main()
