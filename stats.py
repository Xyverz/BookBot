def get_num_words(book):
    words = book.split()
    return(f"Found {len(words)} total words")

def count_letters(words):
    letter_counts = {}
    for char in words.lower():
        if char in letter_counts:
            letter_counts[char] += 1
        else:
            letter_counts[char] = 1
    return (letter_counts)

def sort_on(letters: tuple[str,int]):
    return letters[1]

def chars_dict_to_sorted_list(chars: dict[str,int]) -> list[tuple[str, int]]:
    chars_count = []
#    for char, count in chars.items():
#        chars_tuple = (char, count)
#        chars_count.append(chars_tuple)
    for char, count in chars.items():
        chars_count.append((char, count))
    chars_sort = sorted(chars_count, reverse=True, key=sort_on)
    return chars_sort
