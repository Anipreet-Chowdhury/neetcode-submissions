class Solution:
    def findMin(self, nums: List[int]) -> int:
        l,r = 0,len(nums)-1
        if len(nums) < 2:
            return nums[0]
        while l < r:
            if nums[l] <= nums[r]:
                return nums[l]
                
            m = (l+r)//2
            if nums[m] > nums[r]:
                l = m+1
            else:
                r = m
        return nums[l]