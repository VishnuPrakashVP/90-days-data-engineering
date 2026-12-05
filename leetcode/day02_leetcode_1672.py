# Approach: max of each customer's sum. Time O(m*n), space O(1).
class Solution:
    def maximumWealth(self, accounts: list[list[int]]) -> int:
        return max(sum(customer) for customer in accounts)


"""
Used Generator comprehension to calculate the sum of each customer's wealth and then used the max function to find the maximum wealth among all customers.
This approach has a time complexity of O(m*n), where m is the number of customers and n is the number of accounts per customer, and a space complexity of O(1) since we are not using any additional data structures.
"""
