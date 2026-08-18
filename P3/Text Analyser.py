def findTop5():
    nums = data.values()
    top5Nums = sorted(nums,reverse=True)[:5]
    ret = []
    for topNum in top5Nums:
        for w in data:
            if data[w] == topNum:
                ret.append((w,topNum))
                data.pop(w)
                break
    return ret

# editing unedited text
file = open("test1_q.txt","rt")
uneditedText = file.read()
text = ""
signs = [",",".","!","?","(",")","\'","\"","-"]
for char in uneditedText:
    if not(char in signs):
        if char.isupper():
            char = chr(ord(char) + 32)
        text += char
words = text.split()
# finding the longest word
data = {words[0]:1} # data is a dictionary of -words- and -number of times repeated-
# set up for finding the longest word the optimal way
longestWord = words[0]
otherLongestWords = [longestWord]
longestLent = len(words[0])
for i in range(1,len(words)):
    word = words[i]
    # calculating the longest word
    if len(word) > longestLent:
        longestWord = word
        otherLongestWords = [longestWord]
        longestLent = len(word)
    elif len(word) == longestLent:
        otherLongestWords.append(word)
    # calculating repeated words
    if word in data:
        data[word] += 1
    else:
        data[word] = 1

dataCopy = data.copy()
print(f"All Words: {len(words)}")
print(f"Unique Words: {len(data)}")

print(f"Longest Word:")
for word in otherLongestWords:
    print(f"\t{word}")

print("Top 5 Used Words: ")
top5 = findTop5()
for word in top5:
    print(f"\t{word[0]}\t{word[1]}")

inp = input("Enter A Word: ")
if inp in dataCopy.keys():
    print(f"\t{inp}\t{dataCopy[inp]}")
else:
    print(f"\t{inp}\t{0}")