import numpy as np

def diag(A: np.ndarray) -> np.ndarray:
    """Return the main diagonal of square matrix A."""
    # Your code here
    arr_idx = np.arange(A.shape[0])
    return A[arr_idx, arr_idx]
