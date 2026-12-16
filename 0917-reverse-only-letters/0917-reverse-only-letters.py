class Solution:
    def reverseOnlyLetters(self, s: str) -> str:
        s = list(s)
        l,r = 0, len(s)-1
        while l<r:
            while l<r and (not s[l].isalpha() or not s[r].isalpha()): 
                if not s[l].isalpha(): l+=1
                else: r -=1
            s[l],s[r] = s[r],s[l]
            l +=1
            r -=1
        return ''.join(s)