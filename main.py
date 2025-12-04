import sys

from stats import count_chars, count_words, sort_count


def get_book_text(file_path):
    with open(file_path) as f:
        file_contents = f.read()
    return file_contents


def char_list_print(list):
    for item in list:
        if item["char"].isalpha():
            print(f"{item['char']}: {item['num']}")
    return


def main():
    if len(sys.argv) < 2:
        print("Usage: python3 main.py <path_to_book>")
        sys.exit(1)

    book_path = sys.argv[1]
    book = get_book_text(book_path)
    char_count = count_chars(book)
    sorted = sort_count(char_count)

    print("============ BOOKBOT ============")
    print(f"Analyzing book found at {book_path}...")
    print("----------- Word Count ----------")
    print(f"Found {count_words(book)} total words")
    print("--------- Character Count -------")
    char_list_print(sorted)

    return 0


main()
