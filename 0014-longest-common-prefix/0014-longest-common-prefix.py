class Solution:
    def longestCommonPrefix(self, strs: list[str]) -> str:
        out = ''
        for chars in zip(*strs):
            if len(set(chars))==1:
                out +=chars[0]
            else:
                break
        return out