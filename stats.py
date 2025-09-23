def count_words(book_contents):
    return len(book_contents.split())

def count_characters_dict(book_text):
    char_count = {}
    lowered = book_text.lower()
    for char in lowered:
        if char in char_count:
            char_count[char] += 1
        else:
            char_count[char] = 1

    return char_count


def sort_on(item):
    return item["num"]

def sort_characters_list(char_count):
    list_of_dict = []
    for item in char_count:
        if item.isalpha():
            to_add = {
                "char": item,
                "num": char_count[item]
            }
            list_of_dict.append(to_add)
    list_of_dict.sort(reverse=True, key=sort_on)
    
    return list_of_dict
