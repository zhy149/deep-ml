from collections import Counter


def empirical_pmf(samples):
  """
    Given an iterable of integer samples, return a list of (value, probability)
    pairs sorted by value ascending.
    """
  # 先转为列表，兼容生成器等一次性可迭代对象，同时方便获取总数
  sample_list = list(samples)
  total = len(sample_list)

  if total == 0:
    return []

  # 统计每个值出现的次数
  counts = Counter(sample_list)

  # 按 value 升序排序，并计算对应的概率
  return [(val, count / total) for val, count in sorted(counts.items())]
