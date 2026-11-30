
# Aesop3.py

wordCounts = {}

inFile = open("aesop.txt", "r")
text = inFile.read()
inFile.close()

words = text.split()

for w in words:
    w = w.lower()

    newWord = ""
    for letter in w:
        if letter.isalpha():
            newWord = newWord + letter

    if newWord != "":
        if newWord in wordCounts:
            wordCounts[newWord] = wordCounts[newWord] + 1
        else:
            wordCounts[newWord] = 1

outFile = open("aesop.out", "w")

sortedCounts = sorted(wordCounts.values())

for count in sortedCounts:
    for w in wordCounts:
        if wordCounts[w] == count:
            outFile.write(w + " " + str(count) + "\n")

outFile.close()

print("Word count results saved to aesop.out")
