# Given an integer array nums, return all the triplets [nums[i], nums[j], nums[k]] 
# such that i != j, i != k, and j != k, and nums[i] + nums[j] + nums[k] == 0.

# Notice that the solution set must not contain duplicate triplets.
# Example 1:

# Input: nums = [-1,0,1,2,-1,-4]
# Output: [[-1,-1,2],[-1,0,1]]
# Explanation: 
# nums[0] + nums[1] + nums[2] = (-1) + 0 + 1 = 0.
# nums[1] + nums[2] + nums[4] = 0 + 1 + (-1) = 0.
# nums[0] + nums[3] + nums[4] = (-1) + 2 + (-1) = 0.
# The distinct triplets are [-1,0,1] and [-1,-1,2].
# Notice that the order of the output and the order of the triplets does not matter.

# Example 2:
# Input: nums = [0,1,1]
# Output: []
# Explanation: The only possible triplet does not sum up to 0.
# Example 3:

# Input: nums = [0,0,0]
# Output: [[0,0,0]]
# Explanation: The only possible triplet sums up to 0.

class Solution(object):
    def threeSum(self, nums):
        """
        :type nums: List[int]
        :rtype: List[List[int]]
        """
        triplets = []
        nums.sort()
        for x in range(len(nums)-2):
            if nums[x] == nums[x-1] and x>0:
                continue
            y,z = x+1,len(nums)-1
            while y < z:
                currentsum = nums[x] + nums[y] + nums[z]
                if currentsum == 0 and [nums[x],nums[y],nums[z]] not in triplets:
                    triplets.append([nums[x],nums[y],nums[z]])
                    y+=1
                    z-=1

                    while y<z and nums[y] == nums[y-1]:
                        y+=1
                    while y<z and nums[z] == nums[z+1]:
                        z-=1

                elif currentsum < 0:
                    y+=1
                else:
                    z-=1
        return triplets
        

a = Solution()
print(a.threeSum([-1,0,1,2,-1,-4]))
print(a.threeSum([0,1,1]))
print(a.threeSum([0,0,0]))
print(a.threeSum([-1,0,1,2,-1,-4]))