# Given a sorted array of distinct integers and a target value, 
# return the index if the target is found. If not, 
# return the index where it would be if it were inserted in order.
# You must write an algorithm with O(log n) runtime complexity.
# Example 1:
# Input: nums = [1,3,5,6], target = 5
# Output: 2
# Example 2:
# Input: nums = [1,3,5,6], target = 2
# Output: 1
# Example 3:
# Input: nums = [1,3,5,6], target = 7
# Output: 4

class Solution(object):
    def searchInsert(self, nums, target):
        """
        :type nums: List[int]
        :type target: int
        :rtype: int
        """
        l,r = 0 , len(nums)-1
            
        while l<=r:
            mid = (l+r)//2
            if target < nums[mid]:
                r  = mid-1
            elif target == nums[mid]:
                return mid
            elif target > nums[mid]:
                l = mid+1

        return l
            

a = Solution()
# print(a.searchInsert(nums=[1,3,5,6],target=5))
# print(a.searchInsert(nums=[1,3,5,6],target=2))
# print(a.searchInsert(nums=[1,3,5,6],target=7))
# print(a.searchInsert(nums=[1,3,5,6],target=0))
print(a.searchInsert(nums=[-1,3,5,6],target=0))
        