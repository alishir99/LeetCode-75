class Solution:
    def maxSubArray(self, nums: list[int]) -> int:
        s = 0
        largest = nums[0]
        for n in nums:
            if s<0:
                s = n
            else:
                s +=n
            largest = max(largest, s)
        return largest 