"""LeetCode #53: Maximum Subarray.

Difficulty: Medium
Topics: Array, Dynamic Programming, Kadane's Algorithm

Given a nonempty integer array nums, return the largest sum of any
nonempty contiguous subarray.

Complexity comparison (n = len(nums)):
    Brute force: O(n^2) time, O(1) auxiliary space.
    Kadane:      O(n) time,   O(1) auxiliary space.
"""


def max_subarray_brute_force(nums):
    """Try all contiguous subarrays using a running sum.

    Time: O(n^2), for the nested start/end index loops.
    Auxiliary space: O(1), using only scalar variables.
    """
    max_sum = float('-inf')
    for i in range(len(nums)):
        current_sum = 0
        for j in range(i, len(nums)):
            current_sum += nums[j]
            max_sum = max(max_sum, current_sum)
    return max_sum


def max_subarray_optimized(nums):
    """Use Kadane's algorithm to find the maximum subarray sum.

    At each element, either extend the previous subarray or start anew.
    Time: O(n), for one traversal.
    Auxiliary space: O(1), using two running sums.
    """
    current_sum = nums[0]
    max_sum = nums[0]

    for i in range(1, len(nums)):
        current_sum = max(current_sum + nums[i], nums[i])
        max_sum = max(max_sum, current_sum)
    return max_sum


if __name__ == "__main__":
    test_cases = [
        ([-2, 1, -3, 4, -1, 2, 1, -5, 4], 6),
        ([1], 1),
        ([5, 4, -1, 7, 8], 23),
        ([-5, -2, -8], -2),
        ([0, 0, 0], 0),
        ([2, -1, 3], 4),
    ]

    for nums, expected in test_cases:
        brute = max_subarray_brute_force(nums)
        optimized = max_subarray_optimized(nums)
        assert brute == expected, f"Brute force failed for {nums}"
        assert optimized == expected, f"Kadane failed for {nums}"
        print(f"nums={nums} | Brute Force={brute} | Kadane={optimized}")

    print("All test cases passed!")
