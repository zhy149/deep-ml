import numpy as np

def gradient_direction_magnitude(gradient: list) -> dict:
    """
    Calculate the magnitude and direction of a gradient vector.
    
    Args:
        gradient: A list representing the gradient vector
    
    Returns:
        Dictionary containing:
        - magnitude: The L2 norm of the gradient
        - direction: Unit vector in direction of steepest ascent
        - descent_direction: Unit vector in direction of steepest descent
    """
    # Your code here
    mag = np.linalg.norm(gradient)
    if mag == 0.0:
        as_vec = [0.0]*len(gradient)
        ds_vec = as_vec
    else:
        as_vec = gradient/mag
        ds_vec = as_vec*(-1)
    ret_dict = {"magnitude": mag,
                "direction": as_vec,
                "descent_direction": ds_vec}
    return ret_dict