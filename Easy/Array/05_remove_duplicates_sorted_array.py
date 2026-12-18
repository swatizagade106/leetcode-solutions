"""LeetCode #26: Remove Duplicates from Sorted Array.

Difficulty: Easy
Topics: Array, Two Pointers

Given a sorted integer array, remove duplicates in place so that each
unique value appears once in the first k positions. Return k.
Values after index k - 1 do not matter.

Optimized two-pointer approach:
    Time complexity: O(n) - one pass through the array.
    Auxiliary space complexity: O(1) - no extra collection.
"""


def remove_duplicates(nums):
    """Return the unique count and compact unique values in place.

    k is the next write position; nums[k - 1] is the last unique value.
    i scans the sorted input from left to right.
    """
    if not nums:
        return 0

    k = 1
    for i in range(1, len(nums)):
        if nums[i] != nums[k - 1]:
            nums[k] = nums[i]
            k += 1
    return k


if __name__ == "__main__":
    test_cases = [
        ([1, 1, 2], [1, 2]),
        ([0, 0, 1, 1, 1, 2, 2, 3, 3, 4], [0, 1, 2, 3, 4]),
        ([1, 2, 3, 4], [1, 2, 3, 4]),
        ([2, 2, 2], [2]),
        ([], []),
        ([-2, -2, -1, 0, 0], [-2, -1, 0]),
    ]

    for original, expected in test_cases:
        nums = original.copy()
        k = remove_duplicates(nums)
        assert k == len(expected), f"Incorrect count for {original}"
        assert nums[:k] == expected, f"Incorrect unique elements for {original}"
        print(f"Input: {original} | Unique count: {k} | Unique elements: {nums[:k]}")

    print("All test cases passed!")
