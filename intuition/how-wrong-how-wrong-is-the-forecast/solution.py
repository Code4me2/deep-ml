import numpy as np
def wrongness(forecast, actual):
    deviation = []
    # forecast, actual: temperatures, one per day
    for i in range(len(forecast)):
        deviation.append(np.abs(forecast[i] - actual[i])**2)
    incorrectness = sum(deviation) / len(forecast)
    # return how wrong the forecast was (0 = perfect)
    return incorrectness
    
