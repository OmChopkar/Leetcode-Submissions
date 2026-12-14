class Solution:
    def longestMountain(self, arr):
        n = len(arr)
        longest = 0
        up = 0
        down = 0

        for i in range(n - 1):
            if (down > 0 and arr[i] < arr[i + 1]) or arr[i] == arr[i + 1]:
                up = 0
                down = 0

            if arr[i] < arr[i + 1]:
                up += 1
            elif arr[i] > arr[i + 1]:
                down += 1

            if up > 0 and down > 0:
                longest = max(longest, up + down + 1)

        return longest