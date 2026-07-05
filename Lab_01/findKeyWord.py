

def getPossibleKeys(ctext, key_lens):
    keys = []
    for key_len in key_lens:
        keys.append(getKey(ctext, key_len))
    return keys

letters='abcdefghijklmnopqrstuvwxyz'

def get_frequencies(s):
    return {c:s.count(c)/len(s)*100 for c in letters}

from letter_frequencies import englishFrequency

def dict_distance(dict1, dict2):
    total_distance = 0
    for k in dict1:
        total_distance += (dict1[k]-dict2[k])**2
    return total_distance**0.5

def shift_letter(c, diff):
    return chr((ord(c)-ord('a')+diff)%len(letters)+ord('a'))

def shift_dict(d, diff):
    return {c: d[shift_letter(c, diff)] for c in d}

def getKey(ctext, key_len):
    substrings = []
    for i in range(key_len):
        substrings.append(ctext[i::key_len])
    word = ''
    for substring in substrings:
        subs_frequencies = get_frequencies(substring)
        distances = []
        for i in range(len(letters)):
            distances.append(dict_distance(englishFrequency, shift_dict(subs_frequencies, i)))
        min_index = distances.index(min(distances))
        word += chr(ord('a')+min_index)
    return word
