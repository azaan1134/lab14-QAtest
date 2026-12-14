"""
Дүрэм бол КОД — тиймээс дүрмийг ч тестлэнэ (Лекц 8).
Хэмжүүр бүрд дор хаяж: нэг "зөрчил олох ёстой" тест, нэг "цэвэр мөрийг
зөрчил гэж тоолохгүй" тест бич (false positive-оос сэргийлнэ).

Ажиллуулах:  pytest -v
"""
from check_staff import (check_accuracy, check_completeness, check_consistency,
                         check_timeliness, check_uniqueness, check_validity, k_anonymity)

UNITS = {"U01": "Компьютерийн ухааны тэнхим", "U02": "Программ хангамжийн тэнхим"}


def row(**kw):
    """Толины бүх дүрмийг хангасан ЦЭВЭР мөр. Шаардлагатай талбараа kw-ээр дар."""
    base = {
        "staff_id": "S10001", "lastname": "Бат", "firstname": "Болд",
        "unit_id": "U01", "unit_name": "Компьютерийн ухааны тэнхим",
        "job_title": "Багш", "education": "Магистр",
        "email": "bold.b@example.edu", "ext_phone": "1234", "room": "304",
        "hire_date": "2015-09-01", "updated_at": "2026-03-01",
    }
    base.update(kw)
    return base


def rows_of(*dicts):
    return [(n, d) for n, d in enumerate(dicts, start=2)]


def test_u1_exact_duplicate_is_found():
    rows = rows_of(row(), row())
    assert [n for n, _ in check_uniqueness(rows)] == [3]


def test_u1_clean_rows_have_no_duplicates():
    rows = rows_of(row(), row(staff_id="S10002", firstname="Сүх", email="sukh.b@example.edu"))
    assert check_uniqueness(rows) == []


def codes(found):
    return [(n, why.split()[0]) for n, why in found]


# ------------------------------------------------------------------ Uniqueness (U2)
def test_u2_same_id_other_person_lower_row_is_found():
    rows = rows_of(row(), row(lastname="Дорж", firstname="Сүх", email="sukh.d@example.edu"))
    assert codes(check_uniqueness(rows)) == [(3, "U2")]


def test_u2_different_ids_are_clean():
    rows = rows_of(row(), row(staff_id="S10002", lastname="Дорж", email="b@example.edu"))
    assert check_uniqueness(rows) == []


# ------------------------------------------------------------------ Completeness
def test_c1_placeholders_in_required_field_are_found():
    rows = rows_of(row(email=""), row(email="   "), row(email="-"), row(email="0"),
                   row(email="мэдээлэл байхгүй"), row(email="мэдээлэл байхгvй"))
    assert codes(check_completeness(rows)) == [(n, "C1") for n in range(2, 8)]


def test_c2_placeholder_in_optional_field_is_found():
    rows = rows_of(row(ext_phone="0"), row(room="мэдээлэл байхгvй"), row(room=" "))
    assert codes(check_completeness(rows)) == [(2, "C2"), (3, "C2"), (4, "C2")]


def test_completeness_clean_and_empty_optional_are_not_flagged():
    rows = rows_of(row(), row(ext_phone="", room=""), row(ext_phone="0100"))
    assert check_completeness(rows) == []


# ------------------------------------------------------------------ Validity
def test_validity_bad_formats_are_found():
    rows = rows_of(
        row(email="a@example.edu; b@example.edu"),  # V2
        row(email="a@@example.edu"),                # V3
        row(ext_phone="12345"),                     # V4
        row(room="30"),                             # V5
        row(hire_date="2019/03/15"),                # V6
        row(hire_date="2026-13-01"),                # V6 — байхгүй сар
        row(hire_date="2026-09-02"),                # V7 — as-of-оос хойш
    )
    assert codes(check_validity(rows)) == [(2, "V2"), (3, "V3"), (4, "V4"), (5, "V5"),
                                           (6, "V6"), (7, "V6"), (8, "V7")]


def test_validity_clean_and_boundary_values_are_not_flagged():
    rows = rows_of(row(), row(room="321а"), row(hire_date="2026-09-01"),  # яг as-of = зөв
                   row(ext_phone="", room=""))
    assert check_validity(rows) == []


def test_validity_does_not_double_count_placeholders():
    # Орлуулагч утга бол Completeness — Validity дахин тоолохгүй
    rows = rows_of(row(email=""), row(ext_phone="0"), row(room="-"))
    assert check_validity(rows) == []


# ------------------------------------------------------------------ Consistency
def test_consistency_latin_letters_spaces_and_categories_are_found():
    rows = rows_of(
        row(firstname="Tэмүүлэн"),     # латин T
        row(lastname="Эpдэнэ"),        # латин p
        row(firstname="Бат "),         # төгсгөлийн зай
        row(education="магистр"),      # жижиг үсэг
        row(education="MSc"),
        row(job_title="Лектор"),
    )
    assert codes(check_consistency(rows)) == [(2, "K2"), (3, "K2"), (4, "K1"), (5, "K4"),
                                              (6, "K4"), (7, "K3")]


def test_consistency_clean_and_hyphenated_name_are_not_flagged():
    rows = rows_of(row(), row(lastname="Бат-Эрдэнэ"), row(education="Доктор", job_title="Дэд профессор"))
    assert check_consistency(rows) == []


# ------------------------------------------------------------------ Accuracy
def test_accuracy_unit_mismatch_and_unknown_unit_are_found():
    rows = rows_of(row(unit_name="Программ хангамжийн тэнхим"), row(unit_id="U99"))
    assert codes(check_accuracy(rows, UNITS)) == [(2, "A2"), (3, "A1")]


def test_accuracy_matching_unit_is_not_flagged():
    rows = rows_of(row(), row(unit_id="U02", unit_name="Программ хангамжийн тэнхим"))
    assert check_accuracy(rows, UNITS) == []


# ------------------------------------------------------------------ Timeliness
def test_timeliness_older_than_two_years_is_found():
    rows = rows_of(row(updated_at="2024-08-31"), row(updated_at="2019-11-13"))
    assert codes(check_timeliness(rows)) == [(2, "T1"), (3, "T1")]


def test_timeliness_boundary_2024_09_01_is_not_stale():
    rows = rows_of(row(updated_at="2024-09-01"), row())
    assert check_timeliness(rows) == []


# ------------------------------------------------------------------ k-anonymity
def test_k_anonymity_unique_combination_is_found():
    rows = rows_of(row(), row(staff_id="S10002"), row(staff_id="S10003", job_title="Профессор"))
    assert k_anonymity(rows) == [4]


def test_k_anonymity_shared_combination_is_not_flagged():
    rows = rows_of(row(), row(staff_id="S10002", firstname="Сүх"))
    assert k_anonymity(rows) == []
