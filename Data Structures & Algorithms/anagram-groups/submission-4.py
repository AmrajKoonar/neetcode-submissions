class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        final_array = []
        index = 0
        hashmap = {}
        
        for i in range(len(strs)):
            signature_array = [0]*26
            for j in range(len(strs[i])):
                signature_array[ord(strs[i][j]) - ord("a")] += 1
            
            # locks the array items:
            signature = tuple(signature_array)
            
            if signature not in hashmap:
                hashmap[signature] = index
                final_array.append([strs[i]])
                index += 1
            else:
                final_array[hashmap[signature]].append(strs[i])

        return final_array
            









