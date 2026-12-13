class Solution:
    def find_bound(self, nums, target, find_first):
        left, right = 0, len(nums) - 1
        bound = -1

        while left <= right:
            mid = left + (right - left) // 2
            if nums[mid] == target:
                bound = mid
                if find_first:
                    right = mid - 1
                else:
                    left = mid + 1
            elif nums[mid] < target:
                left = mid + 1
            else:
                right = mid - 1

        return bound

    def searchRange(self, nums, target):
        first = self.find_bound(nums, target, True)
        if first == -1:
            return [-1, -1]
        last = self.find_bound(nums, target, False)
        return [first, last]
        