 Problem 5: Packaging Calculator

Problem Statement
A warehouse needs to pack items into boxes that hold a fixed number of items. Write a Python program to get the total number of items and the capacity of one box. Calculate the minimum number of boxes required.

 Python Code

import math

total_items = int(input())
capacity = int(input())

boxes = math.ceil(total_items / capacity)

print(boxes)


 Output

Input:
25
10

Output:
3


