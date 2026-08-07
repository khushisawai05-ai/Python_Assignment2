#Python program that checks whether a given element exists in a tuple
t=(10,20,30,40,50)
element=int(input("Enter element:"))
if element in t:
    print("Element Found")
else:
    print("Element Not Found")