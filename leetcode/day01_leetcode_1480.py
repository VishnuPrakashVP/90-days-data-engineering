#My solution to the problem: https://leetcode.com/problems/running-sum-of-1d-array/
# Approach 1: running total in a new list. Time O(n), space O(n).
class Solution:
    def runningSum(self, nums: list[int]) -> list[int]:
        output = []
        total = 0
        for num in nums:
            total += num          
            output.append(total)
        return output

# Approach 2: in-place prefix sum. Time O(n), extra space O(1). Overwrites the input list.
class SolutionInPlace:
    def runningSum(self, nums: list[int]) -> list[int]:
        for i in range(1, len(nums)):
            nums[i] += nums[i - 1]     # each slot becomes itself + the total before it
        return nums

"""
Extra space drops to O(1), because no new list is built.
"""
