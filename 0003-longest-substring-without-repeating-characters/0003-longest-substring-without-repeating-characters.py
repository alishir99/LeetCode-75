class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        best = l = 0
        for i in range(len(s)): 
            win = s[l:i]
            while s[i] in win: 
                l +=1 
                win = s[l:i]
            best = max(best, i-l+1)
            
        return best 