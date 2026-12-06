"""
LeetCode 2974: Minimum Number Game

Simulates the game: each round Alice and Bob each remove the smallest number, then Bob
appends his first and Alice hers. https://leetcode.com/problems/minimum-number-game/

Time:  O(n^2)  min() and remove() each scan the list, n/2 rounds
Space: O(n)    the result list
"""

def array_checker(array_obj):
    """This function checks whether the num array meets the necessary conditions for the game."""

    # Check For Length:
    if not (2 <= len(array_obj) <= 100):
        print("The num array does not meet the requirements for the game.\nThe length needs to be between 2 and 100!")
        return []

    # Check The Actual Numbers:
    for p in array_obj:
        if not (1 <= p <= 100):
            print("One of the elements in your array is beyond the [1, 100] bounds.")
            return []

    # Check Whether Length Is Even:
    if not len(array_obj) % 2 == 0:
        print(f"The array is not of even length!")
        return []

    return array_obj

array_input = input("Please enter the array you would like to use in order to play the game:\n")
array_input = [int(x) for x in array_input.split()]
num = array_checker(array_input)
arr = []

while len(num) > 0:
    # Remove Alice First Then Bob:
    alice_min = min(num)
    num.remove(alice_min)
    print(f"Alice removed {alice_min}, from num array.")
    bob_min = min(num)
    num.remove(bob_min)
    print(f"Bob removed {bob_min}, from num array.")

    # Add Bob First Then Alice:
    arr.append(bob_min)
    print(f"Bob added {bob_min} to the arr array.")
    arr.append(alice_min)
    print(f"Alice added {alice_min} to the arr array.")

if len(arr) > 0:
    # Checking Code Ran Properly:
    print(f"Num Should be empty, here is what is in num: {num}")
    print(f"Arr should now be full, here is what is in arr: {arr}")
