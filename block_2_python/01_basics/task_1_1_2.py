text = input("Введите несколько слов: ").split()

un_words = set(text)

upper_words = []
for word in un_words:
    upper_words.append(word.upper())

sorted_words = sorted(upper_words)

print(f"Уникальные слова: {sorted_words}")