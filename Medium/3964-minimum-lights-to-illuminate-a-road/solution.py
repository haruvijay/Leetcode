class Solution:
    def minLights(self, lights: list[int]) -> int:
        n = len(lights)
        diff = [0] * (n + 1)

        for i, v in enumerate(lights):
            if v > 0:
                diff[max(0, i - v)] += 1
                diff[min(n, i + v + 1)] -= 1

        ans = 0
        cov = 0
        for i in range(n):
            cov += diff[i]
            if cov == 0:
                ans += 1
                pos = min(n - 1, i + 1)
                left = max(0, pos - 1)
                right = min(n - 1, pos + 1)
                # Apply the new bulb's coverage from `i` onward
                cov += 1 if left <= i <= right else 0
                diff[right + 1] -= 1

        return ans
