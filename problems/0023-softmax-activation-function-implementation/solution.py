import math
import numpy as np

def softmax(scores: list[float]) -> list[float]:
    # Your code here
    scores_arr = np.array(scores)
    scores_arr -= np.max(scores_arr)
    scores_arr = np.exp(scores_arr)
    # scores_arr -= np.max(scores_arr)
    return (scores_arr/np.sum(scores_arr)).tolist()