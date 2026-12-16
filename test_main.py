
from pythonAssessment import (
    count_specific_word,
    identify_most_common_word,
    calculate_average_word_length,
    count_paragraphs,
    count_sentences
)


# Test 1: Count occurrences of a specific word
def test_count_specific_word():
    assert count_specific_word("Python is great. Python is powerful.", "Python") == 2


# Test 2: Identify the most common word
def test_identify_most_common_word():
    assert identify_most_common_word("apple apple banana orange") == "apple"


# Test 3: Calculate average word length
def test_calculate_average_word_length():
    assert calculate_average_word_length("cat dog") == 3.0


# Test 4: Count paragraphs
def test_count_paragraphs():
    text = "First paragraph.\n\nSecond paragraph."
    assert count_paragraphs(text) == 2


# Test 5: Count sentences
def test_count_sentences():
    text = "Hello! How are you? I am fine."
    assert count_sentences(text) == 3


# Edge case tests
def test_specific_word_not_found():
    assert count_specific_word("", "Python") == 0


def test_empty_text_most_common_word():
    assert identify_most_common_word("") is None


def test_empty_text_average_word_length():
    assert calculate_average_word_length("") == 0


def test_empty_text_paragraphs():
    assert count_paragraphs("") == 1


def test_empty_text_sentences():
    assert count_sentences("") == 1
