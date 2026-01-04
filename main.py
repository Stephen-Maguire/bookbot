from stats import get_num_words, num_of_chars, num_of_chars_list_dict
import sys

def get_book_text(file_path):
    with open(file_path) as file:
        file_as_string = file.read()

    return file_as_string

def main():
    if len(sys.argv) != 2:
        print("Usage: python3 main.py <path_to_book>")
        sys.exit(1)
    else:
        franky = get_book_text(sys.argv[1])
        number_words_in_franky = get_num_words(franky)
        num_chars = num_of_chars(franky)
        num_characs = num_of_chars_list_dict(num_chars)
    print("============ BOOKBOT ============")
    print("Analyzing book found at books/frankenstein.txt...")
    print("----------- Word Count ----------")
    print(f"Found {number_words_in_franky} total words")
    print("--------- Character Count -------")
    for entry in num_characs:
        print(f"'{entry["char"]}: {entry["num"]}'")
    print("============= END ===============")

main()
