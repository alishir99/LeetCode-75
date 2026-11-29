class Solution:
    def mergeAlternately(self, word1: str, word2: str) -> str:
        out = []
        i=0
        while i<len(word1) and i<len(word2): 
            out.append(word1[i])
            out.append(word2[i])
            i +=1
        out.extend(word1[i:] or word2[i:])
        return ''.join(out)