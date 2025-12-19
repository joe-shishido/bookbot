#main bookbot code
def get_book_text(file_path):
    with open(file_path) as file:
        return file.read()
from stats import word_count
from stats import char_counter

def main():
    file_path = "books/frankenstein.txt"
    text = get_book_text(file_path)
    print("Found " + str(word_count(text)) + " total words.")
    print(char_counter(text))
main()
