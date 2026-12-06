"""
LeetCode 258: Add Digits

Repeatedly replaces the number by the sum of its digits until one digit remains.
https://leetcode.com/problems/add-digits/

Time:  O(log n)  the number of digits shrinks quickly
Space: O(log n)  the list of digits
"""

num = 86

while num >= 10:
    num = sum([int(d) for d in str(num)])
    print(num)

print(f"Process finished, with num = {num}")
