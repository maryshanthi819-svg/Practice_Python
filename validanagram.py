class Solution(object):
    def isAnagram(self, s, t):
        """
        :type s: str
        :type t: str
        :rtype: bool
        """
        H1 = {}
        H2 = {}

        for letter in s:
           if letter in H1:
              H1[letter] += 1
           else:
              H1[letter] = 1

        for char in t:
          if char in H2:
             H2[char] += 1
          else:
             H2[char] = 1

        if H1 == H2:
          return True
        else:
          return False

"""Given two strings s and t, return true if t is an anagram of s, and false otherwise.

 

Example 1:

Input: s = "anagram", t = "nagaram"

Output: true"""