class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        hashmap = {}
        arr = []

        for i in range(len(nums)):
            if nums[i] not in hashmap:
                hashmap[nums[i]] = 1
            else:
                hashmap[nums[i]] += 1

        result = sorted(hashmap.items(), key=lambda x: x[1], reverse=True)

        for i in range(k):
            arr.append(result[i][0])

        return arr

