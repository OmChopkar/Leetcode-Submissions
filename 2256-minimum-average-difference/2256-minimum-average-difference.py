class Solution:
    def minimumAverageDifference(self, nums: list[int]) -> int:
        n=len(nums)
        totalSum=sum(nums)
        leftSum=0
        minDiff=float("inf")
        index=0

        for i in range(n):
            leftSum+=nums[i]
            rightSum=totalSum-leftSum
            leftAvg=leftSum//(i+1)
            rightCount=n-i-1
            if rightCount>0:
                rightAvg=rightSum//rightCount
            else:
                rightAvg=0
            
            diff=abs(leftAvg-rightAvg)
            if diff<minDiff:
                minDiff=diff
                index=i

        return index
