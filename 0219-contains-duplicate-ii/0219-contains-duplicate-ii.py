class Solution:
    def containsNearbyDuplicate(self, nums: list[int], k: int) -> bool:
        l = 0
        win = set()
        for i in range(len(nums)): 
            if i-l>k:
                win.remove(nums[l])
                l +=1
            if nums[i] in win: return True 
            win.add(nums[i])
        return False 