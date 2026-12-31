class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        result = []
        product = 1
        non_zero_product = 1
        count_zeros = 0

        for i in range(len(nums)):
            if nums[i] != 0:
                non_zero_product = nums[i] * non_zero_product
            else:
                count_zeros += 1
            product = nums[i] * product

        
        for i in range(len(nums)):
            if nums[i] == 0:
                if count_zeros >= 2:
                    result.append(0)
                else:
                    result.append(non_zero_product)
            else:
                result.append(product//nums[i])
        
        
        return result
