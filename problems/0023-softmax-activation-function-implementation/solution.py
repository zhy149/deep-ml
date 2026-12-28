import math
import numpy as np

def softmax(scores: list[float]) -> list[float]:
    # Your code here
    scores = np.array(scores)
    scores -= np.max(scores)
    exp_scores = np.exp(scores)
    smx_val = exp_scores/np.sum(exp_scores, axis=0)
    return smx_val.tolist()