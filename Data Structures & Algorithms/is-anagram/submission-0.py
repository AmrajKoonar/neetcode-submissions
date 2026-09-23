class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        hash_one = {}
        hash_two = {}

        for word in s:
            hash_one[word] = hash_one.get(word, 0) + 1
        
        for word in t:
            hash_two[word] = hash_two.get(word, 0) + 1
        
        if hash_one == hash_two:
            return True
        return False
