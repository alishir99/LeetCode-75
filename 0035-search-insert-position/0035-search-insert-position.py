class Solution:
    def searchInsert(self, nums: list[int], target: int) -> int:
        def bin_search(l, r): 
            if l>r: return l
            middle = (l+r)//2
            if nums[middle] == target: return middle 
            elif nums[middle] > target: 

                return bin_search(l, middle-1)
            else: 
               return bin_search(middle+1, r)
        return bin_search(0, len(nums)-1)