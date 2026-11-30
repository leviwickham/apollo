# Aesop2.py

wordCount = 0

inFile = open("aesop.txt", "r")
text = inFile.read()
words = text.split()
inFile.close()

for w in words:
    if w == "the":
        wordCount = wordCount + 1

outFile = open("theresults.txt", "w")
outFile.write(str(wordCount))
outFile.close()

print("Count of the is", wordCount)