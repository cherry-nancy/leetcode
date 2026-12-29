class Solution:
    def canCompleteCircuit(self, gas: list[int], cost: list[int]) -> int:
        if sum(gas) < sum(cost):
            return -1

        total = 0
        start = 0
        for i in range(len(gas)):
            total += (gas[i] - cost[i])

            if total < 0:
                total = 0
                start = i + 1
        
        return start
    
    # Youtube https://www.youtube.com/watch?v=lJwbPZGo05A
    # Greedy problem: if at any point the total is less than 0 then we need to start from another point.

# Time complexity: O(n)
# Space complexity: O(1)