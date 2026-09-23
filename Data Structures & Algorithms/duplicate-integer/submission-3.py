class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        hashmap = {}
        for val in nums:
            hashmap[val] = hashmap.get(val, 0) + 1
        
        target = 2
        for key, value in hashmap.items():
            if value >= target:
                return True

        return False