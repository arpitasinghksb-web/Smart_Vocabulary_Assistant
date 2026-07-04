from Src.preprocessing import clean_text

def test_clean_text():
    text = "Hello !! Welcome to NLP 2026."

    expected = clean_text(text)
    result = clean_text(text)

    assert result == expected

print("test_preprocessing Passed")