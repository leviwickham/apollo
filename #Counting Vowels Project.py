#Counting the's Project
word = "theTheTHE"
wordCount = 0
fileName = "aesop.txt"
inFile = open(fileName, "r")
while True:
    r = inFile.read(1)
    if not r:
        break
    if r in word:
        wordCount = wordCount + 1
print("Count of the is", wordCount)
inFile.close()
