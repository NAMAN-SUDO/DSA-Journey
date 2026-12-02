class Solution:
    def findMirrorException(self, nums: list[int]) -> int:
        seen =set(nums)
        def reverse(x:int)->int:
            rev=0
            while x> 0:
                rev= rev*10+x%10
                x//=10
            return rev
        for x in nums:
            if reverse (x) not in seen:
                return x
        return -1