#Python program to count even and odd numbers in a list
numbers=[]
print("Enter 5 numbers:")
for i in range(5):
    num=int(input())
    numbers.append(num)
even=0
odd=0
for n in numbers:
    if n%2==0:
        even+=1
    else:
        odd+=1
print("Odd Numbers:",odd)
print("Even Numbers:",even)