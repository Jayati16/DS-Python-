# -*- coding: utf-8 -*-
"""
The Spam Detector
Linear Search
"""

list1= [10, 20, 30, 40, 50]

key = int(input("Enter Spam id: "))

found = False

for i in range(len(list1)):
    if list1[i] == key:
        print("Spam id found", i)
        found = True
        break

if not found:
    print("Spam id  not found")

