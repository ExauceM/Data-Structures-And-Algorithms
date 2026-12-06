# Data Structures & Algorithms

Data structures implemented from scratch, classic algorithms, and solutions to coding problems, written in Python. Each file opens with a short explanation of the approach and its time and space complexity.

## Structure

| Folder | Contents |
|---|---|
| [`Data Structures/`](Data%20Structures) | Data structures built from first principles |
| [`Algorithms/`](Algorithms) | Searching, sorting and recursion |
| [`Problem Solutions/`](Problem%20Solutions) | Coding problems, including LeetCode |

Java and C++ versions will be added as I work through both languages.

## Data structures

| Structure | Operations | Time | Space | Code |
|---|---|---|---|---|
| Binary search tree | Insert, nested view of the tree | Insert O(log n) average, O(n) worst | O(n) | [Trees.py](Data%20Structures/Trees.py) |

## Algorithms

| Algorithm | Type | Time | Space | Code |
|---|---|---|---|---|
| Binary search | Searching (sorted array) | O(log n) | O(1) | [Binary Search Algorithm.py](Algorithms/Binary%20Search%20Algorithm.py) |
| Interpolation search | Searching (sorted, evenly spread values) | O(log log n) average, O(n) worst | O(1) | [Interpolation Search.py](Algorithms/Interpolation%20Search.py) |
| Bubble sort | Sorting | O(n²) | O(1) | [Bubble Sort.py](Algorithms/Bubble%20Sort.py) |
| Selection sort | Sorting | O(n²) | O(1) | [Selection Sort Algorithm.py](Algorithms/Selection%20Sort%20Algorithm.py) |
| Merge sort | Sorting, divide and conquer | O(n log n) | O(n) | [Merge Sort.py](Algorithms/Merge%20Sort.py) |
| Factorial and power | Recursion | O(n) | O(n) call stack | [Recursion Algorithm.py](Algorithms/Recursion%20Algorithm.py) |

## Problem solutions

| Problem | Technique | Time | Space | Code |
|---|---|---|---|---|
| Find the maximum | Linear scan | O(n) | O(1) | [Find Maximum.py](Problem%20Solutions/Find%20Maximum.py) |
| Number frequency | Hash map counting | O(n) | O(n) | [Number Frequency.py](Problem%20Solutions/Number%20Frequency.py) |
| Remove duplicates | List membership check | O(n²) | O(n) | [Remove Duplicates.py](Problem%20Solutions/Remove%20Duplicates.py) |
| Reverse a string | Building a reversed list | O(n²) | O(n) | [Reverse String.py](Problem%20Solutions/Reverse%20String.py) |
| [Add Digits](https://leetcode.com/problems/add-digits/) (LeetCode 258) | Repeated digit sum | O(log n) | O(log n) | [LeetCode Easy.py](Problem%20Solutions/LeetCode%20Easy.py) |
| [Minimum Number Game](https://leetcode.com/problems/minimum-number-game/) (LeetCode 2974) | Simulation | O(n²) | O(n) | [Minimum Numbers Game.py](Problem%20Solutions/Minimum%20Numbers%20Game.py) |

## Running the code

Python 3.10 or later. Each file runs on its own, for example:

```
python "Algorithms/Merge Sort.py"
```

`Minimum Numbers Game.py` asks for its input in the terminal: type the numbers separated by spaces, for example `5 4 2 3`.
