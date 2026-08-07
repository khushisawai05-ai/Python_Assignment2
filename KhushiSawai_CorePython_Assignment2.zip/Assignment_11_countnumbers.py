#Python program that counts the number of digits in a given integer.
n=int(input("Enter Number:"))
count=0
while n>0:
    n=n//10
    count+=1
print("Total digits=",count)