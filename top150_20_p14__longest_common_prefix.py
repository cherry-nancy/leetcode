class Solution:
    def longestCommonPrefix(self, strs: List[str]) -> str:
        if not strs:
            return ""

        for i in range(len(strs[0])):
            for j in range(1, len(strs)):
                if i == len(strs[j]) or strs[j][i] != strs[0][i]:
                    return strs[0][:i]

        return strs[0]
        

# TC: O(nm) worst case. n is the number of strings, m = length of the shortest string.
# Auxiliary SC: O(1), excluding the returned string.