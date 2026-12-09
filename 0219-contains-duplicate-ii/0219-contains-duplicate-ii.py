class Solution:
    def containsNearbyDuplicate(self, nums: list[int], k: int) -> bool:
        l = 0
        win = set()
        for i in range(len(nums)): 
                if nums[i] in win: return True 
                win.add(nums[i])
                if len(win)>k: 
                    win.remove(nums[l])
                    l +=1
        return False 