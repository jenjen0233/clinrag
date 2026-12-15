from clinrag.data import clean_text

def test_clean_text_fixes_colon_comma_quirk():
    assert clean_text("HISTORY:,  The patient, age 45, has pain.")  == "HISTORY: The patient, age 45, has pain."

def test_clean_text_fixes_whitespace_between():
    assert clean_text("HISTORY:  ,  The patient, age 45, has pain.")  == "HISTORY: The patient, age 45, has pain."