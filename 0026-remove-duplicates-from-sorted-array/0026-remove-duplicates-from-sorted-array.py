class Solution:
    def removeDuplicates(self, nums: list[int]) -> int:
        if not nums:
            return 0
        off = 0
        n = len(nums)
        for cm in range(1,n):
            if nums[cm]!=nums[off] :
                off+=1
                nums[off]=nums[cm]
        return off+1
        