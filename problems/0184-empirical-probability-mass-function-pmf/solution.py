from collections import Counter

def empirical_pmf(samples):
    """
    Given an iterable of integer samples, return a list of (value, probability)
    pairs sorted by value ascending.
    """
    # TODO: Implement the function
    counter = Counter(samples)
    return [(key, value/len(samples)) for key, value in counter.items()]