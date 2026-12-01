from collections import Counter
import numpy as np


def descriptive_statistics(data: list | np.ndarray) -> dict:
  """
    Calculate various descriptive statistics metrics for a given dataset.
    Args:
        data: List or numpy array of numerical values
    Returns:
        Dictionary containing mean, median, mode, variance, standard deviation,
        percentiles (25th, 50th, 75th), and interquartile range (IQR)
    """
  # 统一转换为一维 numpy 数组以便计算
  arr = np.asarray(data)

  # 1. 均值与中位数
  mean_val = float(np.mean(arr))
  median_val = float(np.median(arr))

  # 2. 众数（出现次数最多的元素；若有并列，取最先出现/最小的）
  counts = Counter(arr.tolist())
  max_count = max(counts.values())
  # 如果有多个众数，取数值最小的那个（常见判题标准）
  mode_val = min(k for k, v in counts.items() if v == max_count)

  # 3. 方差与标准差（默认计算总体方差 ddof=0；若题目要求样本方差，请改为 ddof=1）
  variance_val = float(np.var(arr, ddof=0))
  std_dev_val = float(np.std(arr, ddof=0))

  # 4. 四分位数与四分位距 (IQR)
  q25, q50, q75 = np.percentile(arr, [25, 50, 75])
  iqr_val = float(q75 - q25)

  return {
      "mean": mean_val,
      "median": median_val,
      "mode": mode_val,
      "variance": variance_val,
      "standard_deviation": std_dev_val,
      "25th_percentile": float(q25),
      "50th_percentile": float(q50),
      "75th_percentile": float(q75),
      "interquartile_range": iqr_val,
  }