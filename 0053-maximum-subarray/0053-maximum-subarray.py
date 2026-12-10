class Solution:
    def maxSubArray(self, nums: list[int]) -> int:
        output = nums[0]
        s = 0
        for n in nums: 
            if s<0: 
                s = n
            else: 
                s +=n
            output = max(output, s)
        return output 
