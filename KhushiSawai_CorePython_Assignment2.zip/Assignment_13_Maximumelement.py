#Python program to find the largest element in a list
l1=[]
print("Enter 5 numbers:")
i=1
while i<=5:
    num=int(input())
    l1.append(num)
    i+=1
maximum=max(l1)
print("Largest Number=",maximum)