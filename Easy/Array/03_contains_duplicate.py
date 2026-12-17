"""LeetCode #217: Contains Duplicate.

Difficulty: Easy
Topics: Array, Hash Table

Given an integer array nums, return True if any value appears at least
twice, and False if every element is distinct.

Complexity comparison (n = length of nums):
    List approach: O(n^2) worst-case time, O(n) auxiliary space.
    Set approach:  O(n) average time, O(n) auxiliary space.
"""


def contains_duplicate_list(nums):
    """Track seen numbers in a list.

    Time: O(n^2) worst case, because list membership scans elements.
    Auxiliary space: O(n), for the list of previously seen numbers.
    """
    seen = []
    for i in range(len(nums)):
        if nums[i] in seen:
            return True
        seen.append(nums[i])
    return False


def contains_duplicate_set(nums):
    """Track seen numbers in a set for fast average membership checks.

    Time: O(n) on average, because set membership and insertion are
        O(1) on average per element.
    Auxiliary space: O(n), for the set of previously seen numbers.
    """
    seen = set()
    for i in range(len(nums)):
        if nums[i] in seen:
            return True
        seen.add(nums[i])
    return False


if __name__ == "__main__":
    test_cases = [
        ([1, 1, 1, 3, 3, 4, 3, 2, 4, 2], True),
        ([1, 2, 3, 4], False),
        ([1, 2, 3, 1], True),
        ([], False),
        ([5], False),
    ]

    for nums, expected in test_cases:
        list_result = contains_duplicate_list(nums)
        set_result = contains_duplicate_set(nums)
        assert list_result == expected, f"List approach failed: {nums}"
        assert set_result == expected, f"Set approach failed: {nums}"
        print(f"nums={nums} | List={list_result} | Set={set_result}")

    print("All test cases passed!")
