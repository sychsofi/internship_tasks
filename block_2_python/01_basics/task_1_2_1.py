import string

text = input("Введите текст:")

words = text.split()

word_count = {}

for x in words:
     clean_word = x.strip(string.punctuation).lower()
     if clean_word:
      word_count[clean_word] = word_count.get(clean_word, 0) + 1

print(f"Частота каждого уникального слова в текстовом документе: {word_count}")