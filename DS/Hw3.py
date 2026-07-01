# -*- coding: utf-8 -*-


"""
GPS Navigation 
"""

forw=[]
back=[]

def dis(place):
    back.append(place)
   
    
def backw():
    forw.append(back.pop())
    print("Going Back")
    print(back)
    print(forw)
    
def frontw():
    back.append(forw.pop(-1))
    print("Going Forward")
    print(back)
    print(forw)

dis("Gujrat")
dis("Jaipur")
dis("Pune")
dis("Mumbai")
print("Visiting place:")
print(back)
backw()    
frontw()


