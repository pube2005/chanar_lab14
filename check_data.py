import csv
import re
import sys


def check_data(filename):
    issues = []
    emails = {}

    with open(filename, encoding="utf-8", newline="") as file:
        rows = list(csv.DictReader(file))

    # DQ01: Мөрийн тоо
    if len(rows) != 20:
        issues.append(
            f"DQ01: Мөрийн тоо {len(rows)}, байх ёстой нь 20"
        )

    for line, row in enumerate(rows, start=2):

        # DQ05: Хоосон талбар
        for field in ["name", "email", "age", "country", "role"]:
            if not (row.get(field) or "").strip():
                issues.append(
                    f"DQ05: Мөр {line}: {field} хоосон"
                )

        email = (row.get("email") or "").strip()

        if email:
            # DQ02: И-мэйлийн давхардал
            if email in emails:
                issues.append(
                    f"DQ02: Мөр {emails[email]}, {line}: "
                    f"{email} давхардсан"
                )
            else:
                emails[email] = line

            # DQ03: И-мэйлийн формат
            if not re.fullmatch(
                r"[^@\s,;]+@[^@\s,;.]+(?:\.[^@\s,;.]+)+",
                email
            ):
                issues.append(
                    f"DQ03: Мөр {line}: email={email} буруу форматтай"
                )

        # DQ04: Насны муж
        age = (row.get("age") or "").strip()

        if age:
            try:
                if not 0 < int(age) < 120:
                    issues.append(
                        f"DQ04: Мөр {line}: age={age} мужаас гадуур"
                    )
            except ValueError:
                issues.append(
                    f"DQ04: Мөр {line}: age={age} бүхэл тоо биш"
                )

    print(f"Файл: {filename}")
    print(f"Өгөгдлийн мөр: {len(rows)}")

    for issue in issues:
        print(issue)

    print(f"Нийт зөрчил: {len(issues)}")

    if not issues:
        print("PASS: Өгөгдөл бүх шалгалтыг хангасан.")
    else:
        print("FAIL: Өгөгдлийн чанарын зөрчил илэрсэн.")

    return len(issues)


if __name__ == "__main__":
    if len(sys.argv) != 2:
        print("Usage: python3 check_data.py <csv_file>")
        sys.exit(2)

    sys.exit(1 if check_data(sys.argv[1]) else 0)