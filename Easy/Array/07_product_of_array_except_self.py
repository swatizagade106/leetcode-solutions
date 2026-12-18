"""LeetCode #238: Product of Array Except Self.

Difficulty: Medium
Topics: Array, Prefix Product, Suffix Product

Return an array where each position holds the product of all other values.
No division is used.

Complexity (n = len(nums)):
    Brute force: O(n^2) time, O(1) auxiliary space excluding output.
    Optimized:   O(n) time, O(1) auxiliary space excluding output.
Both approaches allocate an O(n) output array.
"""


def product_except_self_brute_force(nums):
    """Multiply all values except the current index using nested loops."""
    result = []
    for i in range(len(nums)):
        product = 1
        for j in range(len(nums)):
            if i != j:
                product *= nums[j]
        result.append(product)
    return result


def product_except_self_optimized(nums):
    """Combine left prefix and right suffix products in the output array."""
    n = len(nums)
    result = [1] * n
    prefix = 1

    for i in range(n):
        result[i] = prefix
        prefix *= nums[i]

    suffix = 1
    for i in range(n - 1, -1, -1):
        result[i] *= suffix
        suffix *= nums[i]

    return result


if __name__ == "__main__":
    test_cases = [
        ([1, 2, 3, 4], [24, 12, 8, 6]),
        ([-1, 1, 0, -3, 3], [0, 0, 9, 0, 0]),
        ([0, 0, 2], [0, 0, 0]),
        ([2, 3], [3, 2]),
        ([-2, -3, -4], [12, 8, 6]),
    ]
    for nums, expected in test_cases:
        brute = product_except_self_brute_force(nums)
        optimized = product_except_self_optimized(nums)
        assert brute == expected, f"Brute force failed for {nums}"
        assert optimized == expected, f"Optimized failed for {nums}"
        print(f"nums={nums} | result={optimized}")
    print("All test cases passed!")
