class Solution:
    def bulbSwitch(self, n: int) -> int:
        if n <= 0:
            return 0
        low = 1
        high = n
        ans = 0
        while low <= high:
            mid = low + (high - low) // 2
            square = mid * mid
            if square <= n:
                ans = mid
                low = mid + 1
            else:
                high = mid - 1
        return ans