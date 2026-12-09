class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        hash_map = set()

        for number in nums:
            if number in hash_map:
                return True
            hash_map.add(number)
            
        return False