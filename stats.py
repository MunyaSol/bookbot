def get_word_count(words):
    word_count = 0
    for word in words.split():
        word_count += 1
    return word_count

def get_letter_count(letters):
    letter_count = {}
    for letter in list(letters.lower()):
        if letter in letter_count:
            letter_count[letter] += 1
        else:
            letter_count[letter] = 1
    return letter_count


def make_list(items):
    not_sorted = []
    for name in items:
        not_sorted.append({"char": name, "num": items[name]})
    return not_sorted

def sort_on(items):
    return items["num"]
