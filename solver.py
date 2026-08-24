from scoring import get_score

def filter_words(possible_words, guess, actual_score):
    remaining_words = []

    #looks thru possible words & keeps only the remaining words
    for word in possible_words:
        simulated_score = get_score(guess, word)
        if simulated_score == actual_score:
            remaining_words.append(word)

    return remaining_words