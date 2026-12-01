class Solution:
    def threeSum(self, nums: list[int]) -> list[list[int]]:
        nums.sort()
        output = []
        
        for i in range(len(nums)): 
            l, r = i+1, len(nums)-1
            if i>0 and nums[i] == nums[i-1]: 
                continue 
            while l < r: 
                s = nums[l]+nums[i]+nums[r]
                if s == 0: 

                    output.append([nums[l], nums[i], nums[r]])
                    l +=1
                    r -=1
                    while l<r and nums[l]==nums[l-1]:
                        l +=1
                elif s < 0: 
                    l +=1
                else: 
                    r -=1
        return output 