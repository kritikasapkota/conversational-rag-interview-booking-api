from app.chunking import chunk_text

def test_fixed():
    assert chunk_text('one two three four five','fixed',3,1)==['one two three','three four five']

def test_sentence():
    assert chunk_text('One two. Three four.','sentence',3,0)==['One two.','Three four.']

def test_empty():
    assert chunk_text('','fixed')==[]
