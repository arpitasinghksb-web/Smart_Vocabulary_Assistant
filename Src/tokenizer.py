"""
This module performs sentence and word tokenization.

"""

import nltk
from nltk.tokenize import sent_tokenize,word_tokenize

nltk.download("punkt",quiet = True)
nltk.download("punkt_tab",quiet= True)

def sentence_tokenizer(text):
    return sent_tokenize(text)


def word_tokenizer(text):
    return word_tokenize(text)

