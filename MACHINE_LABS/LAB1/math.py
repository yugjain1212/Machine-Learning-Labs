import math
import numpy as np
import statistics
from scipy import stats

def sqrt(x):
    return math.sqrt(x)

def means(x):
    return statistics.mean(x)

def medians(x):
    return statistics.median(x)

def modes(x):
    return statistics.mode(x)

def mean(x):
    return np.mean(x)

def median(x):
    return np.median(x)

def mode(x):
    values, counts = np.unique(x, return_counts=True)
    return values[np.argmax(counts)]

def std(x):
    return np.std(x)

def var(x):
    return np.var(x)


def main():
    print(sqrt(25))
    print(mean([1, 2, 3, 4, 5]))
    print(median([1, 2, 3, 4, 5]))
    print(mode([1, 2, 3, 4, 5]))
    print(std([1, 2, 3, 4, 5]))
    print(var([1, 2, 3, 4, 5]))

if __name__ == "__main__":
    main()