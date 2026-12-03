import numpy as np

def linear_regression_gradient_descent(X: np.ndarray, y: np.ndarray, alpha: float, iterations: int) -> np.ndarray:
    """
    Perform linear regression using gradient descent.

    Args:
        X: Feature matrix of shape (m, n) where first column is all ones (for intercept)
        y: Target vector of shape (m,)
        alpha: Learning rate
        iterations: Number of gradient descent iterations
    
    Returns:
        Learned weights as a 1D array of shape (n,)
    """
    theta = np.zeros(X.shape[1])

    for _ in range(iterations):
        y_hat = X@theta
        loss = (y_hat-y)/y.shape[0]
        g = X.T@loss
        theta -= alpha*g
    return theta