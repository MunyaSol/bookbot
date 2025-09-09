from stats import (get_word_count, get_letter_count, make_list, sort_on)
import sys

if len(sys.argv) > 1:
    print("Usage: python3 main.py <path_to_book>")

def get_book_text(book):
    with open(book) as f:
        return f.read()


def main():
    if len(sys.argv) < 2:
        print("Usage: python3 main.py <path_to_book>")
        sys.exit(1)
    else:
        book_path = sys.argv[1]
        text = get_book_text(book_path)
        word_count = get_word_count(text)
        letter_count = get_letter_count(text)
        not_sorted_yet = make_list(letter_count)
        not_sorted_yet.sort(reverse=True, key=sort_on)
        print("============ BOOKBOT ============")
        print(f"Analyzing book found at {sys.argv[1]}...")
        print("----------- Word Count ----------")
        print(f"Found {word_count} total words")
        print("--------- Character Count -------")
        for listing in not_sorted_yet:
            if listing["char"].isalpha():
                print(f"{listing["char"]}: {listing["num"]}")
        print("============= END ===============")
    






main()
