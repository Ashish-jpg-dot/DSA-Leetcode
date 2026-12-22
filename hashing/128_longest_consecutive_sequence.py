# Given an unsorted array of integers nums, 
# return the length of the longest consecutive elements sequence.

# You must write an algorithm that runs in O(n) time.

# Example 1:

# Input: nums = [100,4,200,1,3,2]
# Output: 4
# Explanation: The longest consecutive elements sequence is [1, 2, 3, 4]. Therefore its length is 4.
# Example 2:

# Input: nums = [0,3,7,2,5,8,4,6,0,1]
# Output: 9
# Example 3:

# Input: nums = [1,0,1,2]
# Output: 3


class Solution(object):
    def longestConsecutive(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """
        empty_set = set(nums)
        maxcount = 0
        start = 0
        for num in empty_set:
            if num-1 not in empty_set:
                start = num
                count = 1
                current = num
                while current+1 in empty_set:
                    current+=1
                    count+=1
                maxcount=max(maxcount,count)
        return maxcount


a = Solution()
print(a.longestConsecutive([100,4,200,1,3,2]))
print(a.longestConsecutive([0,3,7,2,5,8,4,6,0,1]))
print(a.longestConsecutive([1,0,1,2]))