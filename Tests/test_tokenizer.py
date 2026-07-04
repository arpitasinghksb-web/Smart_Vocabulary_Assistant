from Src.tokenizer import sentence_tokenizer,word_tokenizer

def test_sentence_tokenizer():

    text = "Hello. Welcome to my NLP project."

    result = sentence_tokenizer(text)

    assert len(result) == 2

def test_word_tokenizer():
    text = "Artificial Intelligence"

    result = word_tokenizer(text)

    assert result == ['Artificial','Intelligence']

print("test_tokenizer Passed")

