#Lab 7 Create your own file of random numbers
import random

maxNumber = int(input("Enter a number between 1 and 1000: "))

while maxNumber < 1 or maxNumber > 1000:
    maxNumber = int(input("Enter a number between 1 and 1000: "))

outFile = open("randomfile.txt", "w")

for i in range(maxNumber):
    number = random.randint(1, 1000)
    outFile.write(str(number) + "\n")

outFile.close()

inFile = open("randomfile.txt", "r")

total = 0
count = 0

for line in inFile:
    total += int(line)
    count += 1

average = total / count

resultsFile = open("results.txt", "w")
resultsFile.write("Sum: " + str(total) + "\n")
resultsFile.write("Average: " + str(average))

inFile.close()
resultsFile.close()