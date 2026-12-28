s = str(input("Введіть слово: "))

vowels = "аеєиіїоуюя"
l_1 = sum(1 for c in s.lower() if c in vowels)

vowels = "бвгґджзйклмнпрстфхцчшщ"
l_2 = sum(1 for c in s.lower() if c in vowels)

l_3 = sum(s.count(d) for d in "0123456789")
l_4 = s.count(' ')

print(f"голосних {l_1}, приголосних {l_2}, інших {l_3 + l_4}")