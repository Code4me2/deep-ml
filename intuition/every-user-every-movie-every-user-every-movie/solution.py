def all_scores(movies, tastes):
    # movies: the catalogue (a numpy array), one row per movie: how much of each genre it has
    # tastes: everyone's tastes (a numpy array), one column per person: tastes[:, j] is how much person j likes each genre
    # return a table: one row per movie, one column per person, each cell how much that person will enjoy that movie
    num_users = len(tastes[0])
    accumulator = [[0] * num_users for _ in movies]

    for movie_idx, movie in enumerate(movies):
        for user_idx in range(num_users):
            for genre_idx, movie_score in enumerate(movie):
                user_score = tastes[genre_idx][user_idx]
                accumulator[movie_idx][user_idx] += movie_score * user_score
    
    return accumulator