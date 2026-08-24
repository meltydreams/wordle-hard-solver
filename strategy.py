import math
from scoring import get_score

def calc_entropy(guess, possible_words):
    pattern_counts = {}

    #simulating guess against every possible remaining ans.
    for word in possible_words:
        pattern = get_score(guess, word)
        pattern_counts[pattern] = pattern_counts.get(pattern, 0) + 1

        entropy = 0.0
        total_words = len(possible_words)

    #calc entropy using probabilities of each pattern
    for count in pattern_counts.values():
        probability = count / total_words
        entropy -= probability * math.log2(probability)

    return entropy

def get_best_guess(possible_words, turn):
    #hardcoding slate as first word because it saves time but tbh its the best (beast mode)
    if turn == 1:
        return "slate"

    best_guess = None
    max_entropy = -1.0

    #eval every valid word to find the one that maximizes information
    for guess in possible_words:
        entropy = calc_entropy(guess, possible_words)

        if entropy > max_entropy:
            max_entropy = entropy
            best_guess = guess

    return best_guess