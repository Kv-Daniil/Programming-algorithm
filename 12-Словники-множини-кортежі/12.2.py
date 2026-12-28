text = "алгоритм це послідовність дій алгоритм має бути скінченним"

words = text.split()
word_freq = {}
for w in words:
    word_freq[w] = word_freq.get(w, 0) + 1

repeated = {w: cnt for w, cnt in word_freq.items() if cnt > 1}
print("Слова > 1 разу:", repeated)