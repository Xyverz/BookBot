from stats import count_letters, get_num_words


def get_book_text(path_to_file):
    with open(path_to_file) as f:
        file_contents = f.read()
        return file_contents

def main():
    book_text = get_book_text("books/frankenstein.txt")
    print(get_num_words(book_text))
    letters = get_book_text("books/frankenstein.txt")
    print(count_letters(letters))

main()
