"""LeetCode #283: Move Zeroes.

Difficulty: Easy
Topics: Array, Two Pointers

Move all zeroes to the end of nums while preserving the relative order of
nonzero elements. Modify the input list in place.

Complexity comparison (n = len(nums)):
    Extra-list approach: O(n) time, O(n) auxiliary space.
    Two-pointer approach: O(n) time, O(1) auxiliary space.
"""


def move_zero(nums):
    """Collect nonzero values, append zeroes, and copy back into nums.

    Time: O(n), from scanning and rebuilding the list.
    Auxiliary space: O(n), for the temporary result list.
    """
    count = 0
    result = []

    for i in range(len(nums)):
        if nums[i] == 0:
            count += 1
        else:
            result.append(nums[i])

    if count > 0:
        for i in range(count):
            result.append(0)

    nums[:] = result  
    return nums


def move_zero_optimized(nums):
    """Swap each nonzero value into the next available front position.

    Time: O(n), since the list is traversed once.
    Auxiliary space: O(1), using only two index variables.
    """
    j = 0

    for i in range(len(nums)):
        if nums[i] != 0:
            nums[i], nums[j] = nums[j], nums[i]
            j += 1

    return nums


if __name__ == "__main__":
    test_cases = [
        ([0, 1, 0, 3, 12], [1, 3, 12, 0, 0]),
        ([0], [0]),
        ([4, 0, 5, 0, 0, 3], [4, 5, 3, 0, 0, 0]),
        ([1, 2, 3], [1, 2, 3]),
        ([0, 0, 0], [0, 0, 0]),
        ([], []),
    ]

    for original, expected in test_cases:
        for name, function in [
            ("Extra list", move_zero),
            ("Two pointers", move_zero_optimized),
        ]:
            nums = original.copy()
            original_id = id(nums)
            function(nums)
            assert nums == expected, f"{name} failed for {original}"
            assert id(nums) == original_id, f"{name} replaced the input list"
        print(f"Input: {original} -> Output: {expected}")

    print("All test cases passed!")
