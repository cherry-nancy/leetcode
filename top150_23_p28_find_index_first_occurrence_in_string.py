class Solution:
    def strStr(self, haystack: str, needle: str) -> int:
        if len(needle) > len(haystack):
            return -1
        
        len_h = len(haystack)
        len_n = len(needle)

        for i in range(0, len_h - len_n + 1):
            j = 0
            while j < len_n:
                if haystack[i + j] != needle[j]:
                    break
                else:
                    j += 1
            if j == len_n:
                return i
        return -1
#time complextiy: m = len(needle), n=len(haystack), O(mn), for every window_start, we may have to iterate at most m time,
# There are n - m + 1 such window_start 's. Thus, it is O((n-m+1).m), which is O(mn)

#space complexity: O(1): there are a handful of variables in the code, and all of them use constant space, hence, 
# the space complexity is constant.
# use this one in interview.


class Solution:
    def strStr(self, haystack: str, needle: str) -> int:
        if len(needle) > len(haystack):
            return -1

        for i in range(len(haystack) - len(needle) + 1):
            if haystack[i: i + len(needle)] == needle:
                return i
        return -1

# TC： O（n+m)
# SC: O(m)