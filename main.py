#main bookbot code
def get_book_text(file_path):
    with open(file_path) as file:
        return file.read()
from stats import word_count
from stats import char_counter
from stats import char_sorter
def main():
    file_path = "books/frankenstein.txt"
    text = get_book_text(file_path)
    chars_dict = char_counter(text) 
    sorted_chars = char_sorter(chars_dict)
    print("============ BOOKBOT ============"
        "\nAnalyzing book found at", file_path, "...")
    print("----------- Word Count ----------")
    print("Found " + str(word_count(text)) + " total words.")
    print("--------- Character Count -------")
    for item in sorted_chars:
        if item["char"].isalpha():
            print(f"{item['char']}: {item['num']}")
    print("============= END ===============")
main()
