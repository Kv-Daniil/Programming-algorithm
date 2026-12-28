s = str(input("Впишіть речення: "))
a = s.split()

words = s.split()
longest = max(words, key=len)

print(f"{len(a)} слова, найдовше слово: \"{longest}\"")