import random
import time
import sys

# ---------------------------
# GAME CONFIG
# ---------------------------

WORD_BANK = {
    "easy": [
        "apple", "table", "chair", "mouse", "money",
        "train", "phone", "plant", "light", "water"
    ],
    "medium": [
        "python", "network", "library", "process",
        "virtual", "package", "science", "problem",
        "laptop", "storage"
    ],
    "hard": [
        "algorithm", "synchronization", "encryption",
        "optimization", "architecture", "microprocessor",
        "virtualization", "multiprocessing", "abstraction"
    ]
}

# Number of rounds per difficulty
ROUNDS = {
    "easy": 5,
    "medium": 6,
    "hard": 7
}

# Score target to win difficulty
LEVEL_GOAL = {
    "easy": 40,
    "medium": 60,
    "hard": 85
}


# ---------------------------
# UTILITY
# ---------------------------

def scramble_word(word):
    scrambled = list(word)
    while True:
        random.shuffle(scrambled)
        out = "".join(scrambled)
        if out != word:
            return out


def give_hint(word, reveal):
    return word[:reveal] + "*" * (len(word) - reveal)


# ---------------------------
# SCORING
# ---------------------------
def calculate_score(attempts, hints, time_taken):
    base = max(12 - attempts, 1)
    time_bonus = max(15 - int(time_taken), 0)
    penalty = hints * 3
    return max(base + time_bonus - penalty, 1)


# ---------------------------
# SINGLE ROUND
# ---------------------------

def play_round(word):
    scrambled = scramble_word(word)
    print("\nScrambled Word:", scrambled)
    print("Commands: 'hint' to reveal letters, 'skip' to give up\n")

    attempts = 0
    hints = 0
    reveal = 1
    start = time.time()

    while True:
        guess = input("Your guess: ").strip().lower()

        if guess == "hint":
            hints += 1
            print("HINT:", give_hint(word, reveal))
            reveal = min(reveal + 1, len(word) - 1)
            continue

        if guess == "skip":
            print("You skipped. The word was:", word)
            return 0

        attempts += 1
        if guess == word:
            time_taken = time.time() - start
            score = calculate_score(attempts, hints, time_taken)

            print("\nCorrect!")
            print("Attempts:", attempts)
            print("Hints Used:", hints)
            print("Time Taken:", round(time_taken, 2), "sec")
            print("Score Earned:", score)
            return score
        else:
            print("Incorrect, try again.")


# ---------------------------
# LEVEL SYSTEM
# ---------------------------

def play_level(difficulty):
    total_score = 0
    rounds = ROUNDS[difficulty]
    target = LEVEL_GOAL[difficulty]

    print(f"\n=== {difficulty.upper()} LEVEL ===")
    print(f"Words to solve: {rounds}")
    print(f"Target Score: {target}\n")

    used_words = []

    for i in range(1, rounds + 1):
        print(f"\n--- WORD {i}/{rounds} ---")

        # Prevent repeating words
        available = [w for w in WORD_BANK[difficulty] if w not in used_words]
        word = random.choice(available)
        used_words.append(word)

        score = play_round(word)
        total_score += score
        print("Current Total Score:", total_score)

    # After all rounds
    if total_score >= target:
        print(f"\nLEVEL COMPLETED! Total Score: {total_score}")
        print("You reached the goal.")
        return True
    else:
        print(f"\nLEVEL FAILED. Total Score: {total_score}")
        print("You did not meet the required goal.")
        return False


# ---------------------------
# MAIN GAME
# ---------------------------

def main():
    print("=== WORD SCRAMBLE GAME ===")
    print("Available Difficulty Levels: easy | medium | hard")

    while True:
        difficulty = input("\nChoose difficulty: ").strip().lower()
        if difficulty not in WORD_BANK:
            print("Invalid option.")
            continue

        success = play_level(difficulty)

        again = input("\nPlay again? (y/n): ").strip().lower()
        if again != "y":
            print("\nThank you for playing!")
            sys.exit()


# ---------------------------
# RUN
# ---------------------------
if _name_ == "_main_":
    main()
