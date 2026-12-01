class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        seen = {}
        for index,val in enumerate(nums):
            left = target - val
            if left in seen:
                return [seen[left],index]
            seen[val] = index