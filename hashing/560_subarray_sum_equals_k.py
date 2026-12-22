# Given an array of integers nums and an integer k, 
# return the total number of subarrays whose sum equals to k.

# A subarray is a contiguous non-empty sequence of elements within an array.
# Example 1:
# Input: nums = [1,1,1], k = 2
# Output: 2
# Example 2:
# Input: nums = [1,2,3], k = 3
# Output: 2

class Solution(object):
    def subarraySum(self, nums, k):
        """
        :type nums: List[int]
        :type k: int
        :rtype: int
        """
        prefix_map = {0: 1}        
        prefix_sum = 0
        count=0

        for num in nums:
            prefix_sum+=num
            required = prefix_sum-k
            if required in prefix_map:
                count += prefix_map[required]
            prefix_map[prefix_sum] = prefix_map.get(prefix_sum, 0) + 1
        return count

a = Solution()
print(a.subarraySum(nums=[1,1,1],k=2))
print(a.subarraySum(nums=[1,2,3],k=3))
print(a.subarraySum(nums = [1, 2, 1, 2, 1],k = 3))
print(a.subarraySum(nums=[1],k=0))