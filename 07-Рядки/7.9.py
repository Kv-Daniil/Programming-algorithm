def caesar_cipher(text: str, k: int) -> str:
    k %= 26  # щоб працювали великі й від'ємні зсуви
    result = []

    for ch in text:
        if "a" <= ch <= "z":
            shifted = chr((ord(ch) - ord("a") + k) % 26 + ord("a"))
            result.append(shifted)
        elif "A" <= ch <= "Z":
            shifted = chr((ord(ch) - ord("A") + k) % 26 + ord("A"))
            result.append(shifted)
        else:
            result.append(ch)

    return "".join(result)


s = "Hello, World!"
k = 3
print(caesar_cipher(s, k))  # Khoor, Zruog!