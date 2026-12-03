import numpy as np

def gradient_descent(X, y, weights, learning_rate, n_epochs, batch_size=1, method='batch'):
    # 1. 保留传入的初始 weights，并转为 float 副本防止修改原数组或整型报错
    weights = np.array(weights, dtype=float, copy=True)
    m = X.shape[0]

    for _ in range(n_epochs):
        if method == 'batch':
            y_hat = X @ weights
            error = (2*(y_hat - y)) / m
            g = X.T @ error
            weights -= learning_rate * g

        elif method == 'stochastic':
            for i in range(m):
                y_hat = X[i] @ weights
                error = 2*(y_hat - y[i])
                g = X[i] * error          # 标量乘 1D 向量用 *
                weights -= learning_rate * g

        elif method == 'mini_batch':
            # 用步长 batch_size 遍历，Python 切片会自动处理末尾不足 batch_size 的余数！
            for start in range(0, m, batch_size):
                end = start + batch_size
                batch_X = X[start:end]
                batch_y = y[start:end]
                y_hat = batch_X @ weights
                error = (2*(y_hat - batch_y)) / batch_X.shape[0]
                g = batch_X.T @ error
                weights -= learning_rate * g

    return weights
