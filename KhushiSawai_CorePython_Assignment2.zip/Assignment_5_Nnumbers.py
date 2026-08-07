#Python program to calculate the sum of the first N natural numbers
n=int(input("Enter N:"))
sum=0
for i in range(1,n+1):
    sum=sum+i
print(sum)
    