# Given two strings s1 and s2, return true if s2 contains a permutation of s1, or false otherwise.

# In other words, return true if one of s1's permutations is the substring of s2.

 

# Example 1:

# Input: s1 = "ab", s2 = "eidbaooo"
# Output: true
# Explanation: s2 contains one permutation of s1 ("ba").
# Example 2:

# Input: s1 = "ab", s2 = "eidboaoo"
# Output: false
# from collections import Counter
class Solution(object):
    def checkInclusion(self, s1, s2):
        window = len(s1)

        if len(s2) < window:
            return False

        dict1 = {}
        for char in s1:
            dict1[char] = dict1.get(char, 0) + 1

        for right in range(len(s2)):
            left = right - window + 1

            if left >= 0:
                dict2 = {}
                for char in s2[left:right + 1]:
                    dict2[char] = dict2.get(char, 0) + 1

                if dict1 == dict2:
                    return True

        return False


a = Solution()
print(a.checkInclusion(s1="ab",s2="eidbaooo"))
# print(a.checkInclusion(s1="ab",s2="eidboaoo"))