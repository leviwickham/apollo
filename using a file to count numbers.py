#big file counting
import sys
print(sys.maxsize)
smallest = sys.maxsize
largest = 0
fileName = "random_numbers_big.txt"
inFile = open(fileName, "r")
k = 0
while True:
    r = inFile.readline()
    s = r.replace("\n", "")
    if not s:
        break
    k = k + 1
    n = int(s)
    if n > largest: 
        largest = n
    if n < smallest:
        smallest = n
print("Count of integers is", k)
print("Largest integer is", largest)
print("Smallest integer is", smallest)
