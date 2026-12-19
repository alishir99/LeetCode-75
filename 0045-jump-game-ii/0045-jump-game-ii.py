class Solution:
    def jump(self, nums: list[int]) -> int:
        jump = l =far = 0
        for i in range(len(nums)-1): 
            far = max(far, i+nums[i])
            if i == l: 
                jump +=1
                l = far
        return jump