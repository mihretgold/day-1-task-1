"""Tests for palindrome checker."""

import pytest

from palindrome import is_palindrome


def test_palindrome_true():
    assert is_palindrome("racecar") is True
    assert is_palindrome("Racecar") is True
    assert is_palindrome("madam") is True
    assert is_palindrome("a") is True
    assert is_palindrome("12321") is True
    assert is_palindrome("A man, a plan, a canal: Panama") is True


def test_palindrome_false():
    assert is_palindrome("hello") is False
    assert is_palindrome("ab") is False


def test_empty_string():
    assert is_palindrome("") is True


def test_non_string():
    assert is_palindrome(123) is False
    assert is_palindrome(None) is False
