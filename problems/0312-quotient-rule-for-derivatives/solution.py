import numpy as np

def calc_val_n_deri(f_coeffs: list, x: float) -> float:
    
    val, deri = 0, 0
    for c in f_coeffs:
        deri = deri*x+val
        val = val*x+c

    return val, deri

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
    try:
        g_val, g_deri = calc_val_n_deri(g_coeffs, x)
        h_val, h_deri = calc_val_n_deri(h_coeffs, x)
        return (g_deri*h_val-h_deri*g_val)/(h_val**2)
    except:
        raise ValueError