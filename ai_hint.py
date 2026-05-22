"""
ai_hint.py — AI-powered hint integration for Evil Wordle.

Calls the Anthropic API to generate strategic hints based on the current
game state. Import get_ai_hint into evil_wordle.py to use it.
"""

import anthropic

# Color codes mirrored here so this module is self-contained
CORRECT_COLOR = "\033[3;1;102m"
WRONG_SPOT_COLOR = "\033[3;1;90;103m"
NOT_IN_WORD_COLOR = "\033[3;1m"

_COLOR_LABELS = {
    CORRECT_COLOR: "GREEN (correct spot)",
    WRONG_SPOT_COLOR: "YELLOW (wrong spot)",
    NOT_IN_WORD_COLOR: "GRAY (not in word)",
}


def _build_prompt(guesses_so_far: list[tuple[str, list]], remaining_words: list[str]) -> str:
    """
    Builds the prompt string sent to the Anthropic API.

    pre:
        guesses_so_far: List of (word, feedback_colors) tuples for every guess made.
        remaining_words: Current pool of possible secret words.
    post:
        Returns a formatted prompt string ready for the API.
    """
    guess_summary = []
    for word, colors in guesses_so_far:
        letter_feedback = [
            f"'{letter}' → {_COLOR_LABELS.get(colors[i], 'unknown')}"
            for i, letter in enumerate(word)
        ]
        guess_summary.append(f"  Word: '{word}' | Feedback: {', '.join(letter_feedback)}")

    history_text = "\n".join(guess_summary) if guess_summary else "  (no guesses yet)"

    remaining_preview = ", ".join(remaining_words[:10])
    if len(remaining_words) > 10:
        remaining_preview += f" ... and {len(remaining_words) - 10} more"

    return (
        "You are a helpful assistant for the word game Evil Wordle. "
        "The player is trying to guess a 5-letter secret word. "
        "Evil Wordle makes the game harder by dynamically shifting the secret word "
        "to maximize difficulty based on the player's guesses.\n\n"
        f"Guesses so far:\n{history_text}\n\n"
        f"Remaining possible secret words ({len(remaining_words)} left): {remaining_preview}\n\n"
        "Give the player one short, strategic hint (2-3 sentences max). "
        "Suggest a good next word to try and briefly explain why. "
        "Do not reveal the secret word."
    )


def get_ai_hint(guesses_so_far: list[tuple[str, list]], remaining_words: list[str]) -> str:
    """
    Calls the Anthropic API and returns a strategic hint for the current game state.

    pre:
        guesses_so_far: List of (word, feedback_colors) tuples representing every
                        guess made so far and the color feedback received.
        remaining_words: The current pool of possible secret words.
    post:
        Returns a non-empty string containing a strategic hint.
        Raises anthropic.APIError (or subclass) on network / API failure.
    """
    prompt = _build_prompt(guesses_so_far, remaining_words)

    client = anthropic.Anthropic()
    message = client.messages.create(
        model="claude-opus-4-5",
        max_tokens=150,
        messages=[{"role": "user", "content": prompt}],
    )
    return message.content[0].text.strip()
