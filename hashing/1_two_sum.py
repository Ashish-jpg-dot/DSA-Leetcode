# Given an array of integers nums and an integer target, return indices of the two numbers such that they add up to target.
# You may assume that each input would have exactly one solution, and you may not use the same element twice.
# You can return the answer in any order.

# Example 1:
# Input: nums = [2,7,11,15], target = 9
# Output: [0,1]
# Explanation: Because nums[0] + nums[1] == 9, we return [0, 1].
# Example 2:
# Input: nums = [3,2,4], target = 6
# Output: [1,2]
# Example 3:
# Input: nums = [3,3], target = 6
# Output: [0,1]



class Solution(object):
    def twoSum(self, nums, target):
        # Dictionary to store number and its index
        num_map = {}
        
        for i, num in enumerate(nums):
            complement = target - num
            if complement in num_map:
                return [num_map[complement], i]  # Found the pair
            num_map[num] = i   # Store current number and index


b=c=a=Solution()
print(a.twoSum([2,7,11,15],9))
print(b.twoSum([3,2,4],6))
print(c.twoSum([3,3],6))
