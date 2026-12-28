class Solution:
    def majorityElement(self, nums: list[int]) -> int:
        counts = {}
        n = len(nums)

        for num in nums:
            counts[num] = counts.get(num, 0) + 1

            if counts[num] > n // 2:
                return 
            

# Time complexity: O(n)
# Space complexity: O(n), more precisely the auxiliary space complexity is O(k), where k is the number of distinct 
# elements encountered. Even with the guarantee that a majority element exists, the number of distinct elements 
# can grow proportionally to n.
# Therefore, the worst-case space complexity is O(n).

# Boyer-Moore voting algorithm

class Solution:
    def majorityElement(self, nums: list[int]) -> int:
        candidate = nums[0]
        count = 0

        for num in nums:
            if count == 0:
                candidate = num

            if num == candidate:
                count += 1
            else:
                count -= 1

        return candidate

# nums = [2, 2, 1, 1, 1, 2, 2]
# time complexity: O(n)
# space complexity: O(1), maintain only two variables.
# Use this one

