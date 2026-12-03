class Solution:
    def combinationSum2(self, candidates: list[int], target: int) -> list[list[int]]:
        candidates.sort()
        output = []
        stack =[]
        def dfs(i, r): 
            if r==0: 
                output.append(stack[:])
                return 
            if r <0: 
                return 
            for j in range(i, len(candidates)): 
                if j>i and candidates[j]==candidates[j-1]: 
                    continue 
                if candidates[j]>r:  break 
                stack.append(candidates[j])
                dfs(j+1, r-candidates[j])
                stack.pop()
        dfs(0, target)
        return output