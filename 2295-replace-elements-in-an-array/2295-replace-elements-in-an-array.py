class Solution:
    def arrayChange(self, nums: list[int], operations: list[list[int]]) -> list[int]:
        pos = {}
        for i in range(len(nums)):
            pos[nums[i]] = i

        for old_val, new_val in operations:
            idx = pos.pop(old_val)
            nums[idx] = new_val
            pos[new_val] = idx

        return nums