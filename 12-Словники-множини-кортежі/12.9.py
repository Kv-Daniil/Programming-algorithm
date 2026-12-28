shop1 = {"хліб": 25, "молоко": 30}
shop2 = {"хліб": 23, "сир": 90}

common = sorted(set(shop1) & set(shop2))
only1 = sorted(set(shop1) - set(shop2))
only2 = sorted(set(shop2) - set(shop1))

common_str = ", ".join(f"{k} (найдешевше {min(shop1[k], shop2[k])})" for k in common)
print(f"спільні: {common_str}; лише в 1: {', '.join(only1)}; лише в 2: {', '.join(only2)}")