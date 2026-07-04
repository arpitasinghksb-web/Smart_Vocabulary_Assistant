"""
This module contains functions for cleaning and preprocessing
text before it is analyzed by the Smart Vocabulary Assistant.

"""

import re
import string
import nltk
from nltk.corpus import stopwords

nltk.download("stopwords",quiet = True)

STOP_WORDS = set(stopwords.words("english"))

def convert_to_lowercase(text):
    return text.lower()

def remove_numbers(text):
    return re.sub(r"\d+","",text)

def remove_punctuation(text):
    return text.translate(str.maketrans("","",string.punctuation))

def remove_extra_spaces(text):
    return re.sub(r"\s+"," ",text).strip()

def remove_stopwords(words):
    return [word for word in words if word not in STOP_WORDS]

def clean_text(text):
    """
    Complete preprocessing pipeline.
    """
    text = convert_to_lowercase(text)
    text = remove_numbers(text)
    text = remove_punctuation(text)
    text = remove_extra_spaces(text)

    return text

