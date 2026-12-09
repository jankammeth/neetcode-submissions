class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        
        remainder = {}

        for i, x in enumerate(nums):
            if x in remainder: return [remainder[x], i]

            remainder[target - x] = i

        
        #for i,_ in enumerate(nums):
        #    for j in range(i+1, len(nums)):
        #        if nums[i] + nums[j] == target: return [i,j]
            