def count_words(text):
    return len(text.split())


def count_chars(text):
    letter_counter = {}

    for letter in text:
        letter = letter.lower()
        if letter in letter_counter:
            letter_counter[letter] = letter_counter[letter] + 1
        else:
            letter_counter[letter] = 1

    return letter_counter


def sort_key(items):
    return items["num"]


def sort_count(char_dict):
    sorted_list = []

    for entry in char_dict:
        # print(entry)
        sorted_list.append({"char": entry, "num": char_dict[entry]})

    sorted_list.sort(reverse=True, key=sort_key)
    return sorted_list
