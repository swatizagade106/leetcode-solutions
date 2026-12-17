"""
LeetCode #1: Two Sum
Difficulty: Easy
Topic: Array, Hash Table

Problem Statement:
Given an array of integers nums and an integer target,
return the indices of two numbers whose sum equals the target.

Example:
    Input: nums = [2, 7, 11, 15], target = 9
    Output: [0, 1]

Approach Comparison:
----------------------------------------------------------------
Approach        Time Complexity        Space Complexity
----------------------------------------------------------------
Brute Force     O(n²)                  O(1)
Hash Map        O(n)                   O(n)
----------------------------------------------------------------

Note:
Hash Map provides O(n) average time complexity.
"""


# Approach 1: Brute Force
def two_sum_brute_force(nums, target):
    """
    Find two indices using nested loops.

    Approach:
        1. Iterate through each element.
        2. Compare it with the remaining elements.
        3. Return indices when their sum equals the target.

    Time Complexity:
        O(n²) - Two nested loops.

    Space Complexity:
        O(1) - No additional data structure is used.
    """

    for i in range(len(nums)):
        for j in range(i + 1, len(nums)):
            if nums[i] + nums[j] == target:
                return [i, j]

    return []


# Approach 2: Hash Map (Optimized)
def two_sum_optimized(nums, target):
    """
    Find two indices using a dictionary (hash map).

    Approach:
        1. Create an empty dictionary to store numbers and indices.
        2. Iterate through the array once.
        3. Calculate complement = target - nums[i].
        4. Check whether the complement exists in the dictionary.
        5. If found, return both indices.
        6. Otherwise, store the current number and its index.

    Time Complexity:
        O(n) - Single traversal with O(1) average dictionary lookup.

    Space Complexity:
        O(n) - Dictionary stores up to n elements.
    """

    seen = {}

    for i in range(len(nums)):
        complement = target - nums[i]

        if complement in seen:
            return [seen[complement], i]

        seen[nums[i]] = i

    return []


# Test Cases
if __name__ == "__main__":

    nums = [2, 7, 11, 15]
    target = 9

    print("Brute Force:", two_sum_brute_force(nums, target))
    print("Optimized:", two_sum_optimized(nums, target))