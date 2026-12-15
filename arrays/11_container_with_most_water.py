# You are given an integer array height of length n. 
# There are n vertical lines drawn such that the two endpoints of the ith line are (i, 0) and (i, height[i]).
# Find two lines that together with the x-axis form a container, such that the container contains the most water.
# Return the maximum amount of water a container can store.
# Notice that you may not slant the container.
# Example 1:
# Input:
# height = [1, 8, 6, 2, 5, 4, 8, 3, 7]
# Output: 49
# Explanation: The above vertical lines are represented by array [1,8,6,2,5,4,8,3,7]. 
# In this case, the max area of water (blue section) the container can contain is 49.
# Example 2:
# Input:
# height = [1, 1]
# Output: 1



class Solution(object):
    def maxArea(self, height):
        """
        :type height: List[int]
        :rtype: int
        """
        pnt1 = 0
        pnt2 = len(height)-1
        width = pnt2 - pnt1
        area = min(height[pnt1],height[pnt2])*width
        max_area = area
        while pnt1 < pnt2:
            width = pnt2 - pnt1
            area = min(height[pnt1],height[pnt2])*width
            if max_area < area:
                max_area = area
            #increment pointer 1
            if min(height[pnt1],height[pnt2])==height[pnt1]:
                pnt1+=1
            #increment pointer 2
            elif min(height[pnt1],height[pnt2])==height[pnt2]:
                pnt2-=1
        return max_area
        


a = Solution()
print(a.maxArea([1,8,6,2,5,4,8,3,7]))
print(a.maxArea([1, 1]))
print(a.maxArea([2, 1]))