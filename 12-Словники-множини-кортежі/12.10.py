def are_anagrams(s1, s2):
    s1 = s1.lower()
    s2 = s2.lower()

    if len(s1) != len(s2):
        return False

    counts = {}
    for ch in s1:
        counts[ch] = counts.get(ch, 0) + 1

    for ch in s2:
        if ch not in counts or counts[ch] == 0:
            return False
        counts[ch] -= 1

    return True


pairs = [("кіт", "тік"), ("кіт", "кит")]
for a, b in pairs:
    answer = "так" if are_anagrams(a, b) else "ні"
    print(f'"{a}" / "{b}" -> {answer}')