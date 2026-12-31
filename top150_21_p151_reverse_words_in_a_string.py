class Solution:
    def reverseWords(self, s: str) -> str:
        words = []
        i = len(s) - 1

        while i >= 0:
            # Skip spaces
            while i >= 0 and s[i] == " ":  
            # i >= 0 still needed because i is continuously decreasing inside each innerloop. 
            # The outer loop's condition is not checked again until the inner loop finishes.
                i -= 1

            if i < 0:
                break

            # Find the boundaries of the word
            j = i
            while i >= 0 and s[i] != " ":
                i -= 1

            words.append(s[i + 1:j + 1])

        return " ".join(words)
    
# TC: O(n)
# SC: O(n)