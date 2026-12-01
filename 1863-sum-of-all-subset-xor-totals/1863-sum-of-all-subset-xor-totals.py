class Solution:
    def subsetXORSum(self, nums: list[int]) -> int:
        s = 0 
        stack = []
        def dfs (i, cur): 
            if i == len(nums): 
                return cur 
            take = dfs(i+1, cur^nums[i])
            skip = dfs(i+1, cur)
            return take+skip
        return dfs(0,0)