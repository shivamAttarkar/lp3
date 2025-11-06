# Huffman Coding Algorithm
# Overall Time Complexity: O(n log n) where n is the number of characters
# Overall Space Complexity: O(n)

from heapq import heappop, heappush


class Node:
    def __init__(self, symbol, freq, left=None, right=None):
        self.symbol = symbol
        self.freq = freq
        self.left = left
        self.right = right
        self.huff = ""

    def __lt__(self, nxt):
        return self.freq < nxt.freq


char = ["A", "B", "C"]
freq = [20, 10, 30]

# Building the Huffman Tree
# Time Complexity: O(n log n) - Initial heap creation O(n), while loop runs n-1 times with O(log n) operations
# Space Complexity: O(n) - Heap stores at most n nodes, tree has 2n-1 nodes total
nodes = []
for i in range(len(char)):
    heappush(nodes, Node(char[i], freq[i]))

while len(nodes) > 1:
    left = heappop(nodes)
    right = heappop(nodes)

    left.huff = "0"
    right.huff = "1"

    new_node = Node(left.symbol + right.symbol, left.freq + right.freq, left, right)
    heappush(nodes, new_node)


def print_nodes(node, val=""):
    """
    Print Huffman codes by traversing the tree
    Time Complexity: O(n) - Visits each node once
    Space Complexity: O(h) - Recursion stack depth where h is height (O(log n) balanced, O(n) worst case)
    """
    new_val = val + node.huff
    if node.left:
        print_nodes(node.left, new_val)
    if node.right:
        print_nodes(node.right, new_val)
    if not node.left and not node.right:
        print(f"{node.symbol}: {new_val}")


print_nodes(nodes[0])
