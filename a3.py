# Fractional Knapsack Problem (Greedy Algorithm)
# Overall Time Complexity: O(n log n) where n is the number of items
# Overall Space Complexity: O(n)

p = [25, 24, 15]  # Profits
w = [18, 15, 10]  # Weights

# Sort items by profit-to-weight ratio in descending order
# Time Complexity: O(n log n) - Sorting dominates
# Space Complexity: O(n) - Creates list of tuples
ratio = sorted(zip(p, w), key=lambda x: x[0] / x[1], reverse=True)
capacity = 20

tp = 0.0
# Greedy selection of items
# Time Complexity: O(n) - Single pass through sorted items
# Space Complexity: O(1) - Only uses constant extra space
for p, w in ratio:
    if capacity >= w:
        tp += p
        capacity -= w
    elif capacity > 0:
        tp += capacity * (p / w)
        capacity = 0
        break
    else:
        break
print(tp)
