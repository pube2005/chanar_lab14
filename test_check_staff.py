"""
Дүрэм бол КОД — тиймээс дүрмийг ч тестлэнэ (Лекц 8).
Хэмжүүр бүрд дор хаяж: нэг "зөрчил олох ёстой" тест, нэг "цэвэр мөрийг
зөрчил гэж тоолохгүй" тест бич (false positive-оос сэргийлнэ).

Ажиллуулах:  pytest -v
"""
from check_staff import check_uniqueness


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

# TODO: U2 болон бусад 5 хэмжүүрийн тестүүд


def test_u2_same_id_different_person():
    rows = rows_of(
        row(),
        row(firstname="Дорж")
    )

    assert check_uniqueness(rows) == [
        (3, "U2 staff_id зөрчил")
    ]


def test_u2_same_person_different_record():
    rows = rows_of(
        row(),
        row(room="305")
    )

    assert check_uniqueness(rows) == []


from check_staff import check_completeness


def test_c1_missing_required_field():
    rows = rows_of(row(email=""))

    assert check_completeness(rows) == [
        (2, "C1 email хоосон")
    ]


def test_c2_placeholder_value():
    rows = rows_of(row(ext_phone="0"))

    assert check_completeness(rows) == [
        (2, "C2 ext_phone орлуулагч утга")
    ]


def test_c2_typo_placeholder():
    rows = rows_of(row(room="мэдээлэл байхгvй"))

    assert check_completeness(rows) == [
        (2, "C2 room орлуулагч утга")
    ]


def test_completeness_clean_row():
    assert check_completeness(rows_of(row())) == []


def test_completeness_optional_empty():
    rows = rows_of(row(ext_phone="", room=""))

    assert check_completeness(rows) == []


def test_completeness_whitespace():
    rows = rows_of(row(room=" "))

    assert check_completeness(rows) == [
        (2, "C1 room хоосон")
    ]


from check_staff import check_validity


def test_v1_invalid_staff_id():
    assert check_validity(rows_of(
        row(staff_id="10001")
    )) == [(2, "V1 staff_id буруу формат")]


def test_v2_invalid_email():
    assert check_validity(rows_of(
        row(email="bold@example")
    )) == [(2, "V2 email буруу формат")]


def test_v2_multiple_emails():
    assert check_validity(rows_of(
        row(email="a@example.edu; b@example.edu")
    )) == [(2, "V2 email буруу формат")]


def test_v3_invalid_phone():
    assert check_validity(rows_of(
        row(ext_phone="123")
    )) == [(2, "V3 ext_phone буруу формат")]


def test_v4_invalid_room():
    assert check_validity(rows_of(
        row(room="304A")
    )) == [(2, "V4 room буруу формат")]


def test_v5_invalid_date_format():
    assert check_validity(rows_of(
        row(hire_date="2019/03/15")
    )) == [(2, "V5 hire_date буруу огноо")]


def test_v5_future_hire_date():
    assert check_validity(rows_of(
        row(hire_date="2030-09-01")
    )) == [(2, "V5 hire_date буруу огноо")]


def test_v5_impossible_date():
    assert check_validity(rows_of(
        row(hire_date="2025-02-30")
    )) == [(2, "V5 hire_date буруу огноо")]


def test_v6_invalid_updated_at():
    assert check_validity(rows_of(
        row(updated_at="2026/03/01")
    )) == [(2, "V6 updated_at буруу огноо")]


def test_validity_clean_row():
    assert check_validity(rows_of(row())) == []


def test_validity_valid_room_suffix():
    assert check_validity(rows_of(
        row(room="321а")
    )) == []


def test_validity_missing_values_not_counted_twice():
    assert check_validity(rows_of(
        row(email="", ext_phone="0",
            room="мэдээлэл байхгvй")
    )) == []


def test_validity_hire_date_boundary():
    assert check_validity(rows_of(
        row(hire_date="2026-09-01")
    )) == []


from check_staff import check_consistency


def test_s1_latin_letter_in_name():
    assert check_consistency(rows_of(
        row(firstname="Tэмүүлэн")
    )) == [(2, "S1 firstname кирилл бус тэмдэгт")]


def test_s2_trailing_whitespace():
    assert check_consistency(rows_of(
        row(firstname="Болд ")
    )) == [(2, "S2 firstname илүүдэл зай")]


def test_s2_internal_whitespace():
    assert check_consistency(rows_of(
        row(lastname="Бат Дорж")
    )) == [(2, "S2 lastname илүүдэл зай")]


def test_s3_invalid_job_title():
    assert check_consistency(rows_of(
        row(job_title="Developer")
    )) == [(2, "S3 job_title буруу ангилал")]


def test_s4_invalid_education():
    assert check_consistency(rows_of(
        row(education="MSc")
    )) == [(2, "S4 education буруу ангилал")]


def test_consistency_clean_row():
    assert check_consistency(rows_of(row())) == []


def test_consistency_hyphenated_name():
    assert check_consistency(rows_of(
        row(firstname="Бат-Эрдэнэ")
    )) == []


def test_consistency_missing_values():
    assert check_consistency(rows_of(
        row(firstname="", education="-")
    )) == []


from check_staff import check_accuracy


def test_a1_unknown_unit_id():
    units = {"U01": "Компьютерийн ухааны тэнхим"}

    assert check_accuracy(
        rows_of(row(unit_id="U99")), units
    ) == [(2, "A1 unit_id лавлахад байхгүй")]


def test_a2_wrong_unit_name():
    units = {"U01": "Компьютерийн ухааны тэнхим"}

    assert check_accuracy(
        rows_of(row(unit_name="Санхүүгийн алба")), units
    ) == [(2, "A2 unit_name лавлахтай зөрсөн")]


def test_accuracy_clean_row():
    units = {"U01": "Компьютерийн ухааны тэнхим"}

    assert check_accuracy(
        rows_of(row()), units
    ) == []


def test_accuracy_missing_unit_id():
    units = {"U01": "Компьютерийн ухааны тэнхим"}

    assert check_accuracy(
        rows_of(row(unit_id="")), units
    ) == []


def test_accuracy_missing_unit_name():
    units = {"U01": "Компьютерийн ухааны тэнхим"}

    assert check_accuracy(
        rows_of(row(unit_name="-")), units
    ) == []


def test_accuracy_exact_name_match():
    units = {"U01": "Компьютерийн ухааны тэнхим"}

    assert check_accuracy(
        rows_of(row(unit_name="Компьютерийн ухааны тэнхим ")),
        units
    ) == [(2, "A2 unit_name лавлахтай зөрсөн")]


from check_staff import check_timeliness


def test_t1_stale_record():
    assert check_timeliness(rows_of(
        row(updated_at="2023-09-01")
    )) == [(2, "T1 updated_at хуучирсан")]


def test_timeliness_recent_record():
    assert check_timeliness(rows_of(
        row(updated_at="2026-03-01")
    )) == []


def test_timeliness_boundary():
    assert check_timeliness(rows_of(
        row(updated_at="2024-09-01")
    )) == []


def test_timeliness_before_boundary():
    assert check_timeliness(rows_of(
        row(updated_at="2024-08-31")
    )) == [(2, "T1 updated_at хуучирсан")]


def test_timeliness_invalid_date():
    assert check_timeliness(rows_of(
        row(updated_at="2024-02-30")
    )) == []


def test_timeliness_missing_date():
    assert check_timeliness(rows_of(
        row(updated_at="")
    )) == []


from check_staff import k_anonymity


def test_k_anonymity_unique_combination():
    rows = rows_of(
        row(),
        row(staff_id="S10002", education="Доктор")
    )

    assert k_anonymity(rows) == [2, 3]


def test_k_anonymity_shared_combination():
    rows = rows_of(
        row(),
        row(staff_id="S10002", firstname="Дорж")
    )

    assert k_anonymity(rows) == []


def test_k_anonymity_mixed_groups():
    rows = rows_of(
        row(),
        row(staff_id="S10002"),
        row(staff_id="S10003", education="Доктор")
    )

    assert k_anonymity(rows) == [4]


def test_k_anonymity_empty_dataset():
    assert k_anonymity([]) == []


def test_k_anonymity_custom_qi():
    rows = rows_of(
        row(),
        row(staff_id="S10002", education="Доктор")
    )

    assert k_anonymity(rows, qi=("unit_id",)) == []
