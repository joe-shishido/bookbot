def word_count(text):
    words = text.lower().split()
    return len(words)




def char_counter(text):
    characters = {}
    for c in text:
        c = c.lower()
        if c not in characters:
            characters[c] = 1
        else:
            characters[c] +=1
    return characters
def sort_on(item):
    return item["num"]
def char_sorter(char_dict):
    sorted_chars = []
    for ch in char_dict:
        sorted_chars.append({"char": ch, "num": char_dict[ch]})
    sorted_chars.sort(reverse=True, key=sort_on)
    return sorted_chars