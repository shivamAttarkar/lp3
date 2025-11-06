# 0/1 Knapsack Problem (Dynamic Programming)
# Overall Time Complexity: O(n × W) where n is number of items and W is knapsack capacity
# Overall Space Complexity: O(n × W)


def knapscak(weights, profits, W):
    """
    Solves 0/1 Knapsack problem using Dynamic Programming
    Time Complexity: O(n × W) - Nested loops fill the DP table
    Space Complexity: O(n × W) - 2D DP table of size (n+1) × (W+1)
    """
    n = len(weights)
    dp = [[0 for _ in range(W + 1)] for _ in range(n + 1)]

    # Fill DP table
    # Time: O(n × W), Space: O(1) extra (excluding dp table)
    for i in range(1, n + 1):
        for w in range(1, W + 1):
            if weights[i - 1] <= w:
                include = dp[i - 1][w - weights[i - 1]] + profits[i - 1]
                exclude = dp[i - 1][w]
                dp[i][w] = max(include, exclude)
            else:
                dp[i][w] = dp[i - 1][w]

    # Backtrack to find included items
    # Time: O(n), Space: O(n) for includedItems list
    w = W
    includedItems = []
    for i in range(n, 0, -1):
        if dp[i][w] != dp[i - 1][w]:
            includedItems.append(i - 1)
            w -= weights[i - 1]
        if w == 0:
            break

    print("DP Table:")
    for i in dp:
        print(i)
    print()

    print("Included Items:")
    for i in includedItems:
        print(f"Item{i}: Profit = {profits[i]}, Weight = {weights[i]}")
    print()
    print(f"Maximum Profit which can be Obtained: {dp[n][-1]}")


profits = [1, 2, 5, 6]
weights = [2, 3, 4, 5]

knapscak(weights, profits, 8)
