def scores(movies, taste):
    accumulator=[]
    for movie in movies:
        score = sum(a * b for a,b in zip(taste, movie))
        accumulator.append(score)
    return accumulator
