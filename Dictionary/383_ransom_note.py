# Given two strings ransomNote and magazine, 
# return true if ransomNote can be constructed by using the letters from magazine and false otherwise.

# Each letter in magazine can only be used once in ransomNote.
# Example 1:
# Input: ransomNote = "a", magazine = "b"
# Output: false
# Example 2:
# Input: ransomNote = "aa", magazine = "ab"
# Output: false
# Example 3:
# Input: ransomNote = "aa", magazine = "aab"
# Output: true
 
class Solution(object):
    def canConstruct(self, ransomNote, magazine):
        """
        :type ransomNote: str
        :type magazine: str
        :rtype: bool
        """
        count = {}
        ret = 0
        for s in magazine:
            if s in count:
                count[s]+=1
                ret+=1
            else:
                count[s] = 1
        
        for char in ransomNote:
            if char in count and count[char] > 0:
                count[char] -= 1
            else:
             return False
        return True 
        


a = Solution()
print(a.canConstruct(ransomNote='aab',magazine="baa"))
print(a.canConstruct(ransomNote='a',magazine="b"))
print(a.canConstruct(ransomNote='aa',magazine="b"))