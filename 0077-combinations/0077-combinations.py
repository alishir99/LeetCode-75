class Solution:
    def combine(self, n: int, k: int) -> list[list[int]]:
        output = []
        stack = []
        def dfs (i, l):
            if l==k:  
                output.append(stack[:])
                return 
            for j in range(i, n+1): 
                stack.append(j)
                dfs(j+1, l+1)
                stack.pop()
        dfs(1, 0)
        return output 