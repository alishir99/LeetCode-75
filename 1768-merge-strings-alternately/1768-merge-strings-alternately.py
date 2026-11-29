class Solution:
    def mergeAlternately(self, word1: str, word2: str) -> str:
        out = []
        for a, b in zip(word1, word2): 
            out.append(a)
            out.append(b)
        n = min(len(word1), len(word2))
        out.extend(word1[n:] or word2[n:])
        return ''.join(out)