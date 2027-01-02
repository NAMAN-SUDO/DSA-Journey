class Solution:
    def maxSubArray(self, nums: list[int]) -> int:
        sum = 0
        maxi = float('-inf')
        n = len(nums)
        for i in range(n):
            sum = sum+nums[i]
            maxi = max(maxi,sum)
            if sum<0:
                sum=0
        return maxi