# Given two strings s and t, return true if t is an anagram of s, and false otherwise.
# Example 1:
# Input:
# s = "anagram"
# t = "nagaram"
# Output: true
# Example 2:
# Input:
# s = "rat"
# t = "car"
# Output: false

class Solution(object):
    def isAnagram(self, s, t):
        """
        :type s: str
        :type t: str
        :rtype: bool
        """
        dict_1 = {}
        dict_2 = {}
        n = len(s) if len(s)==len(t) else  False
        if n & n>0:
            for str in s:
                dict_1[str] = dict_1.get(str,0)+1
                print(dict_1)
            for char in t:
                dict_2[char] = dict_2.get(char,0)+1
                print(dict_2)

            if dict_2==dict_1:
                return True
        return False 
        
            

a = Solution()
print(a.isAnagram("nagaram","anagram"))
print(a.isAnagram("rat","cat"))
