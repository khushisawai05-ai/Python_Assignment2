#Python program that counts the even and odd numbers between 1 and N
n=int(input("Enter N:"))
even=0
odd=0
for i in range(1,n+1):
    if i%2==0:
        even+=1
    else:
        odd+=1
print("Even Numbers:",even)
print("Odd Numbers:",odd)