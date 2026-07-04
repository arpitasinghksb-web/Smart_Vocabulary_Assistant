"""
Retrieve  meanings using WordNet.
"""

import nltk
from nltk.corpus import wordnet

nltk.download("wordnet",quiet=True)
nltk.download("omw-1.4",quiet=True)

def get_meaning(word):

    synsets = wordnet.synsets(word)

    if synsets:
        return synsets[0].definition()
    
    return "Meaning not found."

def get_synonyms(word):

    synonyms = set()

    for syn in wordnet.synsets(word):
        for lemma in syn.lemmas():

            synonyms.add(lemma.name().replace("_"," "))
    
    return list(synonyms)

def get_antonyms(word):
    antonyms = set()

    for syn in wordnet.synsets(word):
        for lemma in syn.lemmas():

            if lemma.antonyms():

                antonyms.add(lemma.antonyms()[0].name())
    
    return list(antonyms)