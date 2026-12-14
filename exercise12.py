import unicodedata

#EXERCISE 1

text = open(r'C:\Users\Sophia\PycharmProjects\exercise12b\jekyllhyde.txt', encoding='utf-8').read()

trigram_counter = {}
punc_marks = {}
for line in text:
    for char in line:
        category = unicodedata.category(char)
        if category.startswith("P"):
            punc_marks[char] = 1

punctuation = ''.join(punc_marks)
print (punctuation)

def split_line(line):
    return line.replace('-', ' ').split

def clean_word(word):
    return word.strip(punctuation).lower()

def count_trigram(trigram):
    key = tuple(trigram)
    if key not in trigram_counter:
        trigram_counter[key] = 1
    else:
        trigram_counter[key] += 1

window = []

def process_word_trigram(word):
    window.append(word)

    if len(window) == 3:
        count_trigram(window)
        add_trigram(window)
        window.pop(0)

def process_text(text):
    for line in text:
        for word in split_line(line):
            word = clean_word(word)
            process_word_trigram(word)

#EXERCISE 2
successor_map = {}

def add_trigram(trigram):
    first, second, third = trigram

    if first not in successor_map:
        successor_map[first] = [second, third]
    else:
        successor_map[first].append(second, third)

#EXERCISE 3

#nah