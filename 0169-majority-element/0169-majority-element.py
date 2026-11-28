class Solution:
    def majorityElement(self, nums: list[int]) -> int:
        major = {}
        for n in nums: 
            major[n] = major.get(n, 0)+1
        
        return sorted(major, key=major.get, reverse=True)[0]