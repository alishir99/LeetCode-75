class Solution:
    def mergeAlternately(self, word1: str, word2: str) -> str:
        out = ""
        i=j=0
        while i<len(word1) and j<len(word2): 
            out = out+(word1[i])
            i +=1
            out = out+(word2[j])
            j +=1
        out = out+word1[i:] if i <len(word1) else out+word2[j:]
        return out