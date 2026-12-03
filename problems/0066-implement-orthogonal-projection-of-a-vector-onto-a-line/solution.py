import numpy as np

def orthogonal_projection(v, L):
    """
    Compute the orthogonal projection of vector v onto line L.

    :param v: The vector to be projected
    :param L: The line vector defining the direction of projection
    :return: List representing the projection of v onto L
    """
    v_arr, l_arr = np.array(v), np.array(L)
    len_proj = np.dot(v_arr, l_arr)/np.linalg.norm(l_arr)
    return ((len_proj/np.linalg.norm(l_arr))*l_arr).tolist()

