def get_score(guess, targ):
    # G = greem
    # Y = yellow
    # B = black (technically gray but who cares)
    score = ["B", "B", "B", "B", "B"]
    targ_letters = list(targ)

    #find green
    for i in range(5):
        if guess[i] == targ[i]:
            score[i] = "G"
            targ_letters[i] = None

    #find yellows
    for i in range(5):
        #only checks nongreens
        if score[i] == "B" and guess[i] in targ_letters:
            score[i] = "Y"
            targ_letters[targ_letters.index(guess[i])] = None

    return "".join(score)