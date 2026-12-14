"""
ТУРШИЛТ: AI-д validators.py-ийг docstring-ГҮЙГЭЭР (зөвхөн код) өгч бичүүлсэн тестүүд.
AI кодыг л "үнэн" гэж үзсэн тул одоогийн зан төлөвийг баталгаажуулна.
"""
import pytest

from validators import is_valid_email, password_strength


@pytest.mark.parametrize("email", ["user@example.com", "a@b", "@example.com", "a@@b.com"])
def test_email_with_at_is_valid(email):
    assert is_valid_email(email) is True


def test_email_without_at_is_invalid():
    assert is_valid_email("userexample.com") is False


def test_email_ending_with_test_com_is_invalid():
    assert is_valid_email("user@test.com") is False


def test_uppercase_test_com_is_not_blocked():
    assert is_valid_email("USER@TEST.COM") is True


@pytest.mark.parametrize("pw,expected", [
    ("abc1234", "weak"),
    ("abcdefgh", "medium"),
    ("12345678", "medium"),
    ("abcdefg1", "strong"),
])
def test_password_strength(pw, expected):
    assert password_strength(pw) == expected
