# -*- coding: utf-8 -*-
"""
Amazon Fulfilement center 
check what's at slot ,find product ,update slot ,check if the belt is full 
"""

list1=['NULL']*8
print(list1)

def update(ind,val):
    list1[ind]=val
    
def display_slot(ind):
    print("Display slot:")
    print(list1[ind])
    
def find(product):
    if product in list1:
        print("Product Found!")
        
    else:
        print("Product not found!")
        
def full_ornot():
    if 'NULL' in list1:
        print("Belt is not full")
        
    else:
        print("Belt full")
        

update(0,"Bag")
update(1,"Pen")
update(2,"Pencil")
update(3,"Books")
print(list1)
display_slot(3)
find("Pen")
full_ornot()
