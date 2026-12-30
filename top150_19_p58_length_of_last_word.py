class Solution:
    def lengthOfLastWord(self, s: str) -> int:
        i = len(s) - 1
        length = 0

        # Skip trailing spaces
        while i >= 0 and s[i] == " ":
            i -= 1

        # Count characters in the last word
        while i >= 0 and s[i] != " ":
            length += 1
            i -= 1

        return length
    

# Idea is only care about the last word, there is no need to process the entire string
# TC: O(n) worst case, but only O(k+t) in practice, where k is the last word's length andt is the number of 
# trailing spaces.
# SC: O(1): no additional list or string is created.