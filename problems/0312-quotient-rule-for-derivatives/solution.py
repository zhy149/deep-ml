import numpy as np

def quotient_rule_derivative(g_coeffs: list, h_coeffs: list, x: float) -> float:
    """
    Compute the derivative of f(x) = g(x)/h(x) at point x using the quotient rule.
    
    Args:
        g_coeffs: Coefficients of numerator polynomial in descending order
        h_coeffs: Coefficients of denominator polynomial in descending order
        x: Point at which to evaluate the derivative
        
    Returns:
        The derivative value f'(x)
    """
    # Your code here
    g_val, h_val = np.polyval(g_coeffs, x), np.polyval(h_coeffs, x)
    g_polyder, h_polyder = np.polyder(g_coeffs, m=1), np.polyder(h_coeffs, m=1)
    g_der, h_der = np.polyval(g_polyder, x), np.polyval(h_polyder, x)
    return (g_der*h_val-h_der*g_val)/(h_val**2)