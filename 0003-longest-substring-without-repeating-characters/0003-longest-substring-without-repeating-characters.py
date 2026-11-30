class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        best = l = 0
        win = set()
        for i in range(len(s)): 
            while win and s[i] in win: 
                win.remove(s[l])
                l +=1
            else: 
                win.add(s[i])
            best = max(best, i-l+1)
            
        return best 