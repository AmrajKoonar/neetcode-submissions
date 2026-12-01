class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        hashmap = {}

        for index in range(len(nums)):
            if nums[index] in hashmap:
                hashmap[nums[index]] += 1
            else:
                hashmap[nums[index]] = 1
        
        for val in hashmap.values():
            if val > 1:
                return True
        return False


        