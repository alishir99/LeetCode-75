class Solution:
    def maxSubArray(self, nums: list[int]) -> int:
        cur = 0
        best = nums[0]
        for i,n in enumerate(nums): 
            if cur <0: 
                cur = 0
            cur +=n
            best = max(best, cur)
        return best 