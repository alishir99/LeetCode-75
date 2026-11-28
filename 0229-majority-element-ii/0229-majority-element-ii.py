class Solution:
    def majorityElement(self, nums: list[int]) -> list[int]:
        major = {}
        for n in nums:
            major[n] = major.get(n, 0)+1
        out = []
        for k,v in major.items(): 
            if v > len(nums)/3: 
                out.append(k)
        return out