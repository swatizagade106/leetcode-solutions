"""LeetCode #121: Best Time to Buy and Sell Stock.

Difficulty: Easy
Topics: Array, Dynamic Programming, Greedy

Given a list of daily stock prices, return the maximum profit from buying
once and selling on a later day. Return 0 if no profitable trade exists.

Complexity comparison (n = number of days):
    Brute force: O(n^2) time, O(1) auxiliary space.
    Optimized:   O(n) time,   O(1) auxiliary space.
"""


def max_profit_brute_force(prices):
    """Check every valid buy/sell pair and return the best profit.

    Time: O(n^2), because all pairs of days are considered.
    Auxiliary space: O(1), because only a few variables are stored.
    """
    max_profit = 0
    for i in range(len(prices)):
        for j in range(i + 1, len(prices)):
            profit = prices[j] - prices[i]
            max_profit = max(max_profit, profit)
    return max_profit


def max_profit_optimized(prices):
    """Track the lowest price so far and the best achievable profit.

    Time: O(n), because each price is visited once.
    Auxiliary space: O(1), because only two tracking variables are used.
    """
    min_price = float('inf')
    max_profit = 0

    for price in prices:
        min_price = min(min_price, price)
        profit = price - min_price
        max_profit = max(max_profit, profit)
    return max_profit


if __name__ == "__main__":
    test_cases = [
        ([7, 1, 5, 3, 6, 4], 5),
        ([7, 6, 4, 3, 1], 0),
        ([2, 4, 1], 2),
        ([5], 0),
        ([], 0),
    ]

    for prices, expected in test_cases:
        brute = max_profit_brute_force(prices)
        optimized = max_profit_optimized(prices)
        assert brute == expected, f"Brute force failed for {prices}"
        assert optimized == expected, f"Optimized failed for {prices}"
        print(f"Prices: {prices} | Brute Force: {brute} | Optimized: {optimized}")

    print("All test cases passed!")