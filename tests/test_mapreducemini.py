from pathlib import Path
from mapreducemini.core import map_words, word_count, word_count_files

def test_map():
    assert map_words("Hello hello") == [("hello", 1), ("hello", 1)]

def test_word_count():
    assert word_count(["a b", "b c"]) == {"a": 1, "b": 2, "c": 1}

def test_empty():
    assert word_count([""]) == {}

def test_files(tmp_path):
    f = tmp_path / "t.txt"
    f.write_text("cat cat dog", encoding="utf-8")
    assert word_count_files([f])["cat"] == 2

def test_single_token():
    assert word_count(["Zoo"]) == {"zoo": 1}
