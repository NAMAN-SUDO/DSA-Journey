class Solution:
    def majorityElement(self, nums: list[int]) -> int:
        cand = 0
        count = 0
        for x in nums:
            if count == 0:
                cand = x
            if x == cand:
                count +=1
            else:
                count-=1
        return cand

        