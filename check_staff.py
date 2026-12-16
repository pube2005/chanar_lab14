#!/usr/bin/env python3
"""
Лаб 14, Ажил 5: өгөгдлийн чанарын дүрэмд суурилсан шалгалт.

Ажиллуулах:  python3 check_staff.py staff.csv units.csv
Спецификаци: DATA_DICTIONARY.md

Функц бүр [(мөрийн_дугаар, шалтгаан), ...] жагсаалт буцаана.
Шалтгаан нь богино дүрмийн код байна (жишээ: "U1" эсвэл "U1 яг ижил мөр").
Нэг мөр нэг хэмжүүрт хэд хэдэн шалтгаантай байж болно. ДҮГНЭЛТ хэсэгт мөрийг
нэг л удаа тоолно.

Зөвхөн Python стандарт сан хэрэглэхэд хангалттай (csv, re, datetime, collections).
"""
import csv
import re
import sys
from collections import Counter
from datetime import date

AS_OF = date(2026, 9, 1)


def load(path):
    """CSV-г [(мөрийн_дугаар, dict), ...] болгоно. Толгой = 1-р мөр."""
    with open(path, encoding="utf-8", newline="") as f:
        return [(n, r) for n, r in enumerate(csv.DictReader(f), start=2)]


# ------------------------------------------------------------------ Uniqueness
def check_uniqueness(rows):
    found = []
    seen = set()
    seen_ids = {}

    for n, r in rows:
        # U1: Бүх талбараараа ижил мөр
        key = tuple(r.values())

        if key in seen:
            found.append((n, "U1 яг ижил мөр"))

        seen.add(key)

        # U2: Нэг ID өөр хүнд олгогдсон
        staff_id = r["staff_id"]
        person = (r["lastname"], r["firstname"])

        if staff_id.strip() in {
            "", "-", "0",
            "мэдээлэл байхгүй",
            "мэдээлэл байхгvй"
        }:
            continue

        if staff_id in seen_ids:
            if seen_ids[staff_id] != person:
                found.append((n, "U2 staff_id зөрчил"))
        else:
            seen_ids[staff_id] = person

    return found


# ------------------------------------------------------------------ Completeness
def check_completeness(rows):
    found = []

    required = {
        "staff_id", "lastname", "firstname",
        "unit_id", "unit_name", "job_title",
        "education", "email", "hire_date",
        "updated_at"
    }

    placeholders = {
        "-", "0",
        "мэдээлэл байхгүй",
        "мэдээлэл байхгvй"
    }

    for n, r in rows:
        for field, value in r.items():
            raw = value or ""
            text = raw.strip()

            if not text:
                if field in required or raw:
                    found.append(
                        (n, f"C1 {field} хоосон")
                    )

            elif text.lower() in placeholders:
                found.append(
                    (n, f"C2 {field} орлуулагч утга")
                )

    return found

# ------------------------------------------------------------------ Validity
def check_validity(rows):
    found = []

    placeholders = {
        "", "-", "0",
        "мэдээлэл байхгүй",
        "мэдээлэл байхгvй"
    }

    def present(value):
        return (value or "").strip().lower() not in placeholders

    def parse_date(value):
        if not re.fullmatch(r"[0-9]{4}-[0-9]{2}-[0-9]{2}", value):
            return None

        try:
            return date.fromisoformat(value)
        except ValueError:
            return None

    for n, r in rows:

        # V1: Staff ID
        value = r["staff_id"]

        if present(value):
            if not re.fullmatch(r"S[0-9]{5}", value):
                found.append((n, "V1 staff_id буруу формат"))

        # V2: Email
        value = r["email"]

        if present(value):
            if not re.fullmatch(
                r"[^@\s,;]+@[^@\s,;.]+(?:\.[^@\s,;.]+)+",
                value
            ):
                found.append((n, "V2 email буруу формат"))

        # V3: Дотоод утас
        value = r["ext_phone"]

        if present(value):
            if not re.fullmatch(r"[0-9]{4}", value):
                found.append((n, "V3 ext_phone буруу формат"))

        # V4: Өрөөний дугаар
        value = r["room"]

        if present(value):
            if not re.fullmatch(r"[0-9]{3}[а-яёөү]?", value):
                found.append((n, "V4 room буруу формат"))

        # V5: Ажилд орсон огноо
        value = r["hire_date"]

        if present(value):
            parsed = parse_date(value)

            if parsed is None or parsed > AS_OF:
                found.append((n, "V5 hire_date буруу огноо"))

        # V6: Шинэчилсэн огноо
        value = r["updated_at"]

        if present(value):
            if parse_date(value) is None:
                found.append((n, "V6 updated_at буруу огноо"))

    return found

# ------------------------------------------------------------------ Consistency
def check_consistency(rows):
    found = []

    placeholders = {
        "", "-", "0",
        "мэдээлэл байхгүй",
        "мэдээлэл байхгvй"
    }

    job_titles = {
        "Профессор",
        "Дэд профессор",
        "Ахлах багш",
        "Багш",
        "Туслах багш",
        "Мэргэжилтэн",
        "Ахлах мэргэжилтэн",
        "Нягтлан бодогч",
        "Номын санч",
        "Инженер",
        "Менежер"
    }

    education_levels = {
        "Бакалавр",
        "Магистр",
        "Доктор"
    }

    def present(value):
        return (value or "").strip().lower() not in placeholders

    for n, r in rows:

        # S1, S2: Овог болон нэр
        for field in ("lastname", "firstname"):
            value = r[field]

            if not present(value):
                continue

            if any(ch.isspace() for ch in value):
                found.append(
                    (n, f"S2 {field} илүүдэл зай")
                )

            letters = "".join(
                ch for ch in value if not ch.isspace()
            )

            if not re.fullmatch(
                r"[А-Яа-яЁёӨөҮү-]+", letters
            ):
                found.append(
                    (n, f"S1 {field} кирилл бус тэмдэгт")
                )

        # S3: Албан тушаал
        value = r["job_title"]

        if present(value) and value not in job_titles:
            found.append(
                (n, "S3 job_title буруу ангилал")
            )

        # S4: Боловсрол
        value = r["education"]

        if present(value) and value not in education_levels:
            found.append(
                (n, "S4 education буруу ангилал")
            )

    return found

# ------------------------------------------------------------------ Accuracy
def check_accuracy(rows, units):
    found = []

    placeholders = {
        "", "-", "0",
        "мэдээлэл байхгүй",
        "мэдээлэл байхгvй"
    }

    def present(value):
        return (value or "").strip().lower() not in placeholders

    for n, r in rows:
        unit_id = r["unit_id"]
        unit_name = r["unit_name"]

        if not present(unit_id):
            continue

        # A1: Лавлахад байхгүй нэгжийн ID
        if unit_id not in units:
            found.append(
                (n, "A1 unit_id лавлахад байхгүй")
            )
            continue

        # A2: Нэгжийн нэр зөрсөн
        if present(unit_name):
            if unit_name != units[unit_id]:
                found.append(
                    (n, "A2 unit_name лавлахтай зөрсөн")
                )

    return found

# ------------------------------------------------------------------ Timeliness
def check_timeliness(rows):
    found = []

    cutoff = AS_OF.replace(year=AS_OF.year - 2)

    for n, r in rows:
        value = r["updated_at"]

        if not value:
            continue

        if not re.fullmatch(
            r"[0-9]{4}-[0-9]{2}-[0-9]{2}", value
        ):
            continue

        try:
            updated = date.fromisoformat(value)
        except ValueError:
            continue

        if updated < cutoff:
            found.append(
                (n, "T1 updated_at хуучирсан")
            )

    return found

# ------------------------------------------------------------------ De-identification
def k_anonymity(
    rows,
    qi=("unit_id", "job_title", "education")
):
    counts = Counter(
        tuple(r[field] for field in qi)
        for _, r in rows
    )

    return [
        n
        for n, r in rows
        if counts[tuple(r[field] for field in qi)] == 1
    ]

# ======================================================== өөрчлөх шаардлагагүй
DIMENSIONS = [
    ("Uniqueness", check_uniqueness), ("Completeness", check_completeness),
    ("Validity", check_validity), ("Consistency", check_consistency),
    ("Accuracy", check_accuracy), ("Timeliness", check_timeliness),
]


def run(staff_path, units_path):
    rows = load(staff_path)
    units = {r["unit_id"]: r["unit_name"] for _, r in load(units_path)}
    total, summary = len(rows), {}
    for dim, fn in DIMENSIONS:
        found = fn(rows, units) if dim == "Accuracy" else fn(rows)
        print(f"\n== {dim} ==")
        for n, why in found:
            print(f"  Мөр {n}: {why}")
        summary[dim] = len({n for n, _ in found})
    print(f"\nДҮГНЭЛТ (нийт {total} мөр)")
    print(f"{'Хэмжүүр':<14}{'Зөрчилтэй мөр':>15}{'Оноо':>9}")
    for dim, _ in DIMENSIONS:
        b = summary[dim]
        print(f"{dim:<14}{b:>15}{100 * (total - b) / total:>8.1f}%")
    print(f"\nk-anonymity (unit_id, job_title, education): ганц таарах (k=1) мөр — {len(k_anonymity(rows))}")
    return summary


if __name__ == "__main__":
    if len(sys.argv) != 3:
        sys.exit("Хэрэглээ: python3 check_staff.py staff.csv units.csv")
    run(sys.argv[1], sys.argv[2])
