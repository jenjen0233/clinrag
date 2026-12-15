from clinrag.data import clean_text
import pytest

@pytest.mark.parametrize(("text", "expected"),
                         [
                             ("HISTORY:,  The patient, age 45, has pain.", "HISTORY: The patient, age 45, has pain."),
                             ("HISTORY:  ,  The patient, age 45, has pain.", "HISTORY: The patient, age 45, has pain.")
                         ])
def test_clean_text(text: str, expected: str)-> None:
    assert clean_text(text)  == expected