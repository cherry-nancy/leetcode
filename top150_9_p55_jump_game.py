class Solution:
    def canJump(self, nums: List[int]) -> bool:
        max_reach = 0

        for i, num in enumerate(nums):
            # If the current index is beyond the farthest
            # reachable position, you cannot reach it or any
            # subsequent position.
            if i > max_reach:
                return False

            max_reach = max(max_reach, i + num)

            if max_reach >= len(nums) - 1:
                return True

    
# Greedy forward, don't need to know the exact jumping path. You only
# need to keep track of the farthest index you can reach.
# TC: O(n), SC: O(1)

# A greedyy problem is a problem that can be solved by making the 
# best local choice at each step, without reconsidering previous 
# decisions, while still achievinga globally optimal or correct
# solution.

# In this problem, the greedy choice is safe because a larger reachable
# range always contains all the possibilities of a smaller reachable 
# range. You never sacrifice any future options by expanding it.
