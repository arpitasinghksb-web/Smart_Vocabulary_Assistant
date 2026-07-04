from Src.dictionary import get_meaning

def test_dictionary():
    meaning = get_meaning("computer")

    assert meaning != "Meaning not found."

print("test_dictionary Passed")