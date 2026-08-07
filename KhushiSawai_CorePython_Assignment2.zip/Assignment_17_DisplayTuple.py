#Python program that creates a tuple of five elements and displays it.
values=[]
print("Enter 5 values:")
for i in range(5):
    val=int(input())
    values.append(val)
t=tuple(values)
print("Output:",t)