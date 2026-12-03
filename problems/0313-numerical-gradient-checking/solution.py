import numpy as np


def numerical_gradient_check(f, x, analytical_grad, epsilon=1e-7):
    """
    Perform numerical gradient checking using centered finite differences.
    """
    # 确保 x 是浮点型数组，避免整数数组加减 epsilon 时被截断
    x = x.astype(np.float64)
    numerical_grad = np.zeros_like(x)

    # 使用 np.nditer 遍历 x 的每一个元素（支持任意维度的数组）
    it = np.nditer(x, flags=['multi_index'], op_flags=['readwrite'])
    while not it.finished:
        idx = it.multi_index
        old_val = x[idx]

        # 计算 f(x + epsilon)
        x[idx] = old_val + epsilon
        fx_plus = f(x)

        # 计算 f(x - epsilon)
        x[idx] = old_val - epsilon
        fx_minus = f(x)

        # 恢复原值，防止影响后续元素的计算
        x[idx] = old_val

        # 中心差分公式
        numerical_grad[idx] = (fx_plus - fx_minus) / (2 * epsilon)
        it.iternext()

    # 计算相对误差 (使用 L2 范数)
    numerator = np.linalg.norm(numerical_grad - analytical_grad)
    denominator = np.linalg.norm(numerical_grad) + np.linalg.norm(
        analytical_grad
    )
    relative_error = numerator / max(denominator, 1e-8)

    return numerical_grad, relative_error
