class Solution:
    def subsetsWithDup(self, nums: list[int]) -> list[list[int]]:
        nums.sort()
        output = []
        stack = []
        def dfs (i): 
            if i == len(nums):
                output.append(stack[:])
                return 
            stack.append(nums[i])
            dfs(i+1)
            stack.pop()
            while i+1 < len(nums) and nums[i+1] == nums[i]:
                i +=1
            dfs(i+1)
        dfs(0)
        return output 
