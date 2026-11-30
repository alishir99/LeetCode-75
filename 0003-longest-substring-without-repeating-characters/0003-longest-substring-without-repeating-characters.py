class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        inx = [-1]*128
        best = l = 0
        for i in range(len(s)): 
            if inx[ord(s[i])] >=l:
                
                l = inx[ord(s[i])]+1
            inx[ord(s[i])] = i
            best = max(best, i-l+1) 
            
        return best 