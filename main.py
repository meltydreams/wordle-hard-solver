from load_words import load_words
from scoring import get_score
from solver import filter_words
from strategy import get_best_guess

def main():

    print("Loading words...")
    possible_words, backup_words = load_words()
    print(f"Loaded {len(possible_words)} primary words\n")
    print("Instructions: Enter feedback using G (Green), Y (Yellow), B (Black/Gray) -- Ex: BGGYB\n")

    history = []
    turn = 1

    while turn <= 6:
        print(f"Turn {turn}:")
        print(f"Words remaining: {len(possible_words)}")

        #typo safeguard
        if not possible_words:
            print("Error: No words match that pattern! Double-check your previous inputs.")
            break

        #look for optimal guess
        guess = get_best_guess(possible_words, turn)
        print(f"Best guess: {guess}")

        #get results from user
        feedback = input("Enter results or press Q to quit:").strip().upper()
        if feedback == "Q":
            print("Quitting...")
            break

        #wincon
        if feedback == "GGGGG":
            print(f"Solved in {turn} turns!")
            break

        #save history before filtering (stupid edge case that i hate)
        history.append((guess, feedback))

        #edge case that i hate for random words that arent in the answer pool
        test_pool = filter_words(possible_words, guess, feedback)
        if not test_pool:
            possible_words = backup_words

            # ffwd the backup list using all past turns
            for past_guess, past_feedback in history:
                possible_words = filter_words(possible_words, past_guess, past_feedback)
        else:
            possible_words = test_pool

        turn = turn + 1;

    if turn > 6:
        print("Out of turns, you lose")

if __name__ == "__main__":
    main()
