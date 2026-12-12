from typing import List


class Solution:

  def maxProduct(self, nums: List[int]) -> int:
    # Keep track of the two largest and two smallest numbers
    max1 = max2 = float("-inf")
    min1 = min2 = float("inf")

    for x in nums:
      if x >= max1:
        max2 = max1
        max1 = x
      elif x > max2:
        max2 = x

      if x <= min1:
        min2 = min1
        min1 = x
      elif x < min2:
        min2 = x

    # Best magnitude from two distinct elements in nums
    best_pair_mag = max(
        abs(max1 * max2),
        abs(min1 * min2),
        abs(max1 * min1),
        abs(max2 * min2),
    )

    return best_pair_mag * 100_000
