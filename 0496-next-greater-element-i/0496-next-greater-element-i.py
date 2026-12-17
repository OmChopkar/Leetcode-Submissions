class Solution:
    def nextGreaterElement(self, nums1, nums2):
        next_greater = {}
        stack = []

        for num in nums2:
            while stack and stack[-1] < num:
                popped = stack.pop()
                next_greater[popped] = num
            stack.append(num)

        ans = []
        for x in nums1:
            if x in next_greater:
                ans.append(next_greater[x])
            else:
                ans.append(-1)

        return ans
