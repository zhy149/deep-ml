import numpy as np

def matrixmul(a:list[list[int|float]],
              b:list[list[int|float]])-> list[list[int|float]]:
    mat_a, mat_b = np.array(a), np.array(b)
    if mat_a.shape[1] != mat_b.shape[0]:
        return -1 # shapes of matrix don't align can't mult
    return np.dot(mat_a, mat_b)