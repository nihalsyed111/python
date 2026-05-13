from math import sqrt 
myList = []
tot = 0
n=int(input("enter the number of elements:"))
print("enter",n," the Items:")
for i in range(n):
    item = int(input())
    myList.append(item)
    tot += item

mean = tot / n
tot = 0
for item in myList:
    tot += (item - mean) * (item - mean)
var = tot / n
std = sqrt(var) 
print("Mean:", mean)
print("Variance:", var)
print("Standard Deviation:", std)