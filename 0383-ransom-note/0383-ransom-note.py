class Solution:
    def canConstruct(self, ransomNote: str, magazine: str) -> bool:
        rans = {}
        mag = {}
        for c in ransomNote: 
            rans[c] = rans.get(c, 0)+1
        for c in magazine: 
            mag[c] = mag.get(c, 0)+1
        for k, v in rans.items(): 
            if k not in mag or mag[k] <v: 
                return False 
        return True 
