"""
AI (Claude Opus 5.5)-ийн бичсэн тестүүд — validators.py-ийн docstring СПЕЦИФИКАЦИЙН дагуу.
Код спецификациас зөрвөл тест СПЕЦИФИКАЦИЙГ дагана.
"""
import pytest

from validators import is_valid_email, password_strength


# ---------------------------------------------------------------- is_valid_email
# Бүх дүрэм биелсэн → True
@pytest.mark.parametrize("email", [
    "a@b.co",
    "user@example.com",
    "first.last@mail.example.org",
    "a@sub.test.com",          # test.com-ийн дэд домэйн — өөр домэйн
])
def test_valid_emails(email):
    assert is_valid_email(email) is True


# Дүрэм 1: '@' яг НЭГ
@pytest.mark.parametrize("email", [
    "userexample.com",         # 0 ширхэг
    "a@@b.com",                # 2 ширхэг (дараалсан)
    "a@b@c.com",               # 2 ширхэг (тусдаа)
])
def test_rule1_exactly_one_at(email):
    assert is_valid_email(email) is False


# Дүрэм 2: '@'-ийн дараа дор хаяж нэг '.'
@pytest.mark.parametrize("email", [
    "user@localhost",
    "a@bcom",
])
def test_rule2_dot_after_at(email):
    assert is_valid_email(email) is False


def test_rule2_dot_only_before_at_is_not_enough():
    # '.' нь '@'-ийн ӨМНӨ байгаа ч ДАРАА байхгүй
    assert is_valid_email("first.last@domain") is False


def test_rule2_empty_domain_label():
    # '@'-ийн дараа '.' байгаа ч домэйны нэр хоосон.
    # ЗАСВАР (оюутан): спецификаци тодорхойгүй — дүрэм 2 зөвхөн "дор хаяж нэг '.'"
    # гэж шаарддаг, домэйны хэсэг бүр хоосон биш байх дүрэм алга. Спецификацийг
    # үгчлэн дагаж True гэж хүлээнэ; README-ийн "Тодруулах асуулт"-д бүртгэсэн.
    assert is_valid_email("a@.com") is True


# Дүрэм 3: '@'-ийн өмнөх хэсэг хоосон биш
def test_rule3_empty_local_part():
    assert is_valid_email("@example.com") is False


# Дүрэм 4: test.com домэйныг хүлээж авахгүй
def test_rule4_test_com_rejected():
    assert is_valid_email("user@test.com") is False


def test_rule4_test_com_uppercase_rejected():
    # Домэйн нэр том/жижиг үсэг ялгахгүй
    assert is_valid_email("A@TEST.COM") is False


def test_rule4_similar_domain_allowed():
    assert is_valid_email("user@mytest.com") is True


# ---------------------------------------------------------------- password_strength
@pytest.mark.parametrize("pw", ["", "a", "abc123", "Abcd123"])   # урт 0..7
def test_weak_when_shorter_than_8(pw):
    assert password_strength(pw) == "weak"


def test_boundary_length_7_is_weak():
    assert password_strength("abc1234") == "weak"


def test_boundary_length_8_letters_and_digit_is_strong():
    assert password_strength("abcdefg1") == "strong"


@pytest.mark.parametrize("pw", [
    "abcdefgh",    # тоо дутуу
    "12345678",    # үсэг дутуу
    "!@#$%^&*",    # хоёулаа дутуу
])
def test_medium_when_digit_or_letter_missing(pw):
    assert password_strength(pw) == "medium"


@pytest.mark.parametrize("pw", ["password1", "1234567a", "Abc12345", "a1!a1!a1"])
def test_strong_when_letter_and_digit(pw):
    assert password_strength(pw) == "strong"
