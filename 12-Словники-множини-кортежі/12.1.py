text = "алгоритм це послідовність дій алгоритм має бути скінченним"

freq = {}
for ch in text:
    if ch != " ":
        freq[ch] = freq.get(ch, 0) + 1

# Сортуємо пари (символ, частота) за спаданням частоти
top3 = sorted(freq.items(), key=lambda x: x[1], reverse=True)[:3]
print("Топ-3 символи:", ", ".join(f"{ch}:{cnt}" for ch, cnt in top3))