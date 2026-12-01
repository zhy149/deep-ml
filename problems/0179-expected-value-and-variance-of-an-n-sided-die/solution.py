def dice_statistics(n: int) -> tuple[float, float]:
  """
    Compute the expected value and variance of a fair n-sided die roll.

    Args:
        n (int): Number of sides of the die

    Returns:
        tuple: (expected_value, variance)
    """
  # 期望值公式: E[X] = (n + 1) / 2
  expected_value = (n + 1) / 2

  # 方差公式: Var(X) = (n^2 - 1) / 12
  variance = (n**2 - 1) / 12

  return (float(expected_value), float(variance))
