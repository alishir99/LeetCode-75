class Solution:
    def canJump(self, nums: list[int]) -> bool:
        far = 0
        n = len(nums)-1
        for i in range(len(nums)): 
            if i > far: return False 
            far = max(far, i+nums[i])
            if far >= n: return True 
             
        return False 