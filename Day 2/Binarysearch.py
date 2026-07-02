# -*- coding: utf-8 -*-
"""
E-commerce Price filter
"""

arr = [100, 200, 300, 200, 500, 600, 700]

target= int(input("Enter Target price: "))

low = 0
high = len(arr) - 1
found = False

while low <= high:
    mid = (low + high) // 2

    if arr[mid] == target:
        print("Price found", mid)
        found = True
        break
    elif arr[mid] < target:
        low = mid + 1
    else:
        high = mid - 1

if not found:
    print("Price not found")