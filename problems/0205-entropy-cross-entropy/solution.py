import numpy as np

def entropy_and_cross_entropy(P: list[float], Q: list[float]) -> tuple[float, float]:
    """
    Compute entropy of P and cross-entropy between P and Q.
    
    Args:
        P: True probability distribution
        Q: Predicted probability distribution
    
    Returns:
        Tuple of (entropy H(P), cross-entropy H(P,Q))
    """
    # Your code here
    h_p, h_pq = 0.0, 0.0
    for i in range(len(P)):
        if P[i] > 0:
            h_p += (-P[i])*np.log(P[i])
        if Q[i] > 0:
            h_pq += (-P[i])*np.log(Q[i])
    return (h_p, h_pq)