def distance(a, b):
    accumulator = 0
    for coord_a, coord_b in zip(a, b):
        accumulator+=(coord_b - coord_a)**2
    distance = (accumulator)**0.5
    return distance
    pass
