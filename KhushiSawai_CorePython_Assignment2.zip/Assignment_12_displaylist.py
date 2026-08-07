#Python program to create a list of five numbers and display all elements
l1= []
print("Enter 5 numbers:")
i=1
while i<=5:
    num=int(input())
    l1.append(num)
    i+=1
print("output:")
print(l1)