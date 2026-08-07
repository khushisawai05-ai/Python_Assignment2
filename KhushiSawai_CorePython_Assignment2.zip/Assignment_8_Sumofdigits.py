#Python program that calculates the sum of digts of a given number
n=int(input("Enter N:"))
sum=0
while n>0:
    digit=n%10
    sum=sum+digit
    n=n//10
print("Output:",sum)