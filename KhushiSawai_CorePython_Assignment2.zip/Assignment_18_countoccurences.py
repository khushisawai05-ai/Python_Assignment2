#Python program to count how many times an element appears in a tuple
t=(10,20,30,40,50)
value=int(input("Enter value:"))
count=t.count(value)
print(value,"appears",count,"times")