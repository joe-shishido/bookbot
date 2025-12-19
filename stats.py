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

