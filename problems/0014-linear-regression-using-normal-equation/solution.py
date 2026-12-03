import numpy as np
def linear_regression_normal_equation(X: list[list[float]], y: list[float]) -> list[float]:
    # Your code here, make sure to round
    x_arr, y_arr = np.array(X), np.array(y)
    w_lstsq, _, _, _ = np.linalg.lstsq(x_arr, y_arr,rcond=None)
    return w_lstsq