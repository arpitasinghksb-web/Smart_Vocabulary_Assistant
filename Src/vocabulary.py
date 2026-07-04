"""
Extract meaningful unique words.
"""

import string

def extract_unique_words(words):

    cleaned_words = []

    for word in words:
        word = word.strip(string.punctuation)

        if word.isalpha():

            cleaned_words.append(word)
    unique_words = sorted(set(cleaned_words))

    return unique_words
