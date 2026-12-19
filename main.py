import sys

from stats import chars_dict_to_sorted_list, count_letters, get_num_words

if len(sys.argv) < 2:
    print("Usage: python3 main.py <path_to_book>")
    sys.exit(1)

bookname = sys.argv[1]

def get_book_text(path_to_file):
    with open(path_to_file) as f:
        file_contents = f.read()
        return file_contents

def print_report():
    book_text = get_book_text(bookname)
    letters = count_letters(book_text)
    print("============ BOOKBOT ============")
    print(f"Analyzing book found at {bookname}")
    print("----------- Word Count ----------")
    print(get_num_words(get_book_text(bookname)))
    print("--------- Character Count -------")
    for char, count in (chars_dict_to_sorted_list(letters)):
        if not char.isalpha():
            continue
        print(f"{char}: {count}")

def main():
    # book_text = get_book_text(bookname)
    # print(get_num_words(book_text))
    # letters = count_letters(book_text)
    # print(chars_dict_to_sorted_list(letters))
    return print_report()

main()
