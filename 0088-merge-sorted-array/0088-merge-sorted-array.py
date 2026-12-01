class Solution:
    def merge(self, nums1: list[int], m: int, nums2: list[int], n: int) -> None:
        """
        Do not return anything, modify nums1 in-place instead.
        """
        i = j = 0
        temp = []
        while i !=m and j !=n: 
            if nums1[i]<nums2[j]: 
                temp.append(nums1[i])
                i +=1
            else: 
                temp.append(nums2[j])
                j +=1
        temp = temp+nums1[i:m] + nums2[j:n]
        nums1[:] = temp  
