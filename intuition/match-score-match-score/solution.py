def match(taste, movie):
    # taste: how much you like each genre [action, romance, horror, comedy]
    accumulator = 0
    for coord_a, coord_b in zip(taste, movie):
        accumulator += (coord_a*coord_b)
    return accumulator
    # movie: how much of each genre the movie has
    # return one number: how much you'll enjoy it
    pass
