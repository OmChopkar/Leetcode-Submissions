class Solution:
    def findErrorNums(self, nums: list[int]) -> list[int]:
        seen={}
        duplicate=-1
        for i in nums:
            if i in seen:
                duplicate=i
            else:
                seen[i]=1
        missing=-1
        n=len(nums)
        for x in range(1, n + 1):
            if x not in seen:
                missing=x
                break
        return [duplicate, missing]