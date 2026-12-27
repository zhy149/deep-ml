import math

def uncertainty(chances):
    # chances: one chance per outcome, adding up to 1
    # return how uncertain the outcome is (0 = you already know)
    entropy = 0.0
    for p in chances:
        if p > 0:
            entropy += (-p)*math.log2(p)
    return entropy
