class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        hashmap = {}
        index = 0
        for val in nums:
            complement = target - val
            if complement in hashmap:
                return [ hashmap[complement], index]
            
            hashmap[val] = index
            index += 1