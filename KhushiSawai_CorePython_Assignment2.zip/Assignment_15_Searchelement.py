#Python program to search for an element in a list.
numbers=[]
print("Enter 5 numbers:")
for i in range(5):
    num=int(input())
    numbers.append(num)
search=int(input("Enter number to search:"))
if search in numbers:
    print(search,"is present in the list.")
else:
    print(search,"is not present in the list.")