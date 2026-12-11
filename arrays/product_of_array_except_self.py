# Given an integer array nums, return an array answer such that answer[i]
#  is equal to the product of all the elements of nums except nums[i].
# The product of any prefix or suffix of nums is guaranteed to fit in a 32-bit integer.
# You must write an algorithm that runs in O(n) time and without using the division operation.
# Example 1:

# Input: nums = [1,2,3,4]
# Output: [24,12,8,6]
# Example 2:

# Input: nums = [-1,1,0,-3,3]
# Output: [0,0,9,0,0]
 
class Solution(object):
    def productExceptSelf(self, nums):
        """
        :type nums: List[int]
        :rtype: List[int]
        """
        n = len(nums)
        prefix = 1
        suffix = 1
        product = 1
        product_array = [1]*n

        # Prefix: Left to Right
        for i in range(n):
            product_array[i] = prefix
            prefix *= nums[i]

        # Suffix: Right to Left
        for i in range(n - 1, -1, -1):
            product_array[i] = suffix*product_array[i]
            suffix = (suffix*nums[i])

        return product_array


a = Solution()
print(a.productExceptSelf(nums=[1,2,3,4]))