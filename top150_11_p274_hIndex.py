class Solution:
    def hIndex(self, citations: List[int]) -> int:
        citations.sort(reverse=True)   # O(n log n)

        h = 0
        for i in range(len(citations)): # O(n)
            if citations[i] >= i + 1:
                h = i + 1
            else:
                break

        return h
    
# sorting: Time complexity: O(nlog(n))
# After sorting in descending order,
# citations[i] is the minimum number of citations among the first i + 1 papers.

class Solution:
    def hIndex(self, citations: list[int]) -> int:
        n = len(citations)
        bucket = [0] * (n+1)

        for c in citations:
            bucket[min(n, c)] += 1
        
        h = n
        papers = bucket[n]

        while papers < h:
            h -= 1
            papers += bucket[h]

        return h 
    
# logic: https://www.youtube.com/watch?v=mgG5KFTvfPw    
# time complexity: O(n)
# Space complexity: O(n)
