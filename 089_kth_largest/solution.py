"""
Problem #89: Find K-th Largest Element
Date: 2026-11-30

Returns the k-th largest element of a list by sorting in descending order.
k is 1-based: k=1 returns the maximum element.
"""

def k_largest(arr: list, k):
    arr.sort(reverse=True)
    return arr[k - 1]


arr = [12, 31, 231, 24, 235, 65, 346, 3]

print(k_largest(arr, 3))