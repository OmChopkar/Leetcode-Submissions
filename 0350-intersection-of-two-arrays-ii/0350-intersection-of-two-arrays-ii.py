class Solution:
    def intersect(self, nums1: list[int], nums2: list[int]) -> list[int]:
        counts = {}
        for num in nums1:
            if num in counts:
                counts[num]=counts[num] + 1
            else:
                counts[num]=1

        result=[]
        for num in nums2:
            if num in counts and counts[num]>0:
                result.append(num)
                counts[num]=counts[num]-1
        return result