#main bookbot code
def get_book_text(file_path):
    with open(file_path) as file:
        return file.read()


def main():
    file_path = "books/frankenstein.txt"
    text = get_book_text(file_path)
    print(text)
main()
