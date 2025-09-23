from stats import count_words, count_characters_dict, sort_characters_list
import sys

def get_book_text(path_to_book):
    with open(path_to_book) as f:
        return f.read()
    
def print_report(book_path, num_words, sorted_list_of_dict):
    print("============ BOOKBOT ============")
    print(f"Analyzing book found at {book_path}...")
    print("----------- Word Count ----------")
    print(f"Found {num_words} total words")
    print("--------- Character Count -------")
    
    for entry in sorted_list_of_dict:
        print(f"{entry['char']}: {entry['num']}")

    print("============= END ===============")

def main():
    if len(sys.argv) != 2:
        print("Usage: python3 main.py <path_to_book>")
        sys.exit(1)
        
    book_path = sys.argv[1]
    book_text = get_book_text(book_path)
    num_words = count_words(book_text)
    char_count_dict = count_characters_dict(book_text)
    sorted_list_of_dict = sort_characters_list(char_count_dict)
    print_report(book_path, num_words, sorted_list_of_dict)



main()