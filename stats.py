#this function takes a string and returns the number of words
def get_num_words(huge_string):
    words = huge_string.split()
    number_of_words = len(words)
    return(number_of_words)

#this function takes a string, converts it to lower case
# and creates a dictionary whose key is a character and
# whose entry is the number of times that character was used 
def num_of_chars(huge_string):
    lower_string = huge_string.lower()
    num_chars = {}
    for char in lower_string:
        if char in num_chars:
            num_chars[char] += 1
        else:
            num_chars[char] = 1
    return num_chars

# A function that takes a dictionary and returns the value of the "num" key
# This is how the `.sort()` method knows how to sort the list of dictionaries
def sort_on(items):
    return items["num"]

#this fucntion takes a dictionary with key a character
#and the entry a number and then returns a sorted list of
#dictionaries, each one with "char": key_character, "num": key_number
def num_of_chars_list_dict(num_of_chars):
    num_of_chars_list_dict = []
    for key_name, entry_value in num_of_chars.items():
        new_dict = {"char": key_name, "num": entry_value}
        num_of_chars_list_dict.append(new_dict)
    num_of_chars_list_dict.sort(reverse=True, key=sort_on)
    return num_of_chars_list_dict