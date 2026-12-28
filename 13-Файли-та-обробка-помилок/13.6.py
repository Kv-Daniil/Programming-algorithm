def read_int(prompt, inputs=None):
    iterator = iter(inputs) if inputs is not None else None

    while True:
        if iterator is not None:
            try:
                raw = next(iterator)
            except StopIteration as e:
                raise ValueError(
                    "Список введень вичерпано: коректного цілого числа не знайдено"
                ) from e
        else:
            raw = input(prompt)

        try:
            return int(raw.strip())
        except ValueError:
            if iterator is None:
                print("Помилка: введіть ціле число.")


if __name__ == "__main__":
    mock_inputs = ["abc", "3.5", "  -42  ", "100"]
    result = read_int("Введіть ціле число: ", inputs=mock_inputs)
    print("Прочитане число:", result)