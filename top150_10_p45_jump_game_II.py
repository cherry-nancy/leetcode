class Solution:
    def jump(self, nums: List[int]) -> int:
        jumps = 0
        current_end = 0
        farthest = 0

        for i in range(len(nums) - 1):
            farthest = max(farthest, i + nums[i])

            if i == current_end:
                jumps += 1
                current_end = farthest

        return jumps
    
    # Still don't understand it.
    

class Solution:
    def jump(self, nums: List[int]) -> int:
        res=0 
        l = r = 0
        while r < len(nums) - 1:
            farthest = 0
            for i in range(l, r + 1):
                fathest = max(farthest, i + nums[i])
            l = r + 1  # It ensures that the windows never overlap
            r = farthest
            res += 1
        return res 
    
# This solution combines Greedy and Breadth-first search concepts without actually usnig a queue.
# The fundamental idea is: instead of deciding which specific index to jump to, examine all newly reachable positions within the 
# current number of jumps and determine the farthest position reachable with one additional jump.
# Even though there are nested loops, the total number of inner-loop iterations across all outer-loop iternations is at most n.

