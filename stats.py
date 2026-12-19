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
