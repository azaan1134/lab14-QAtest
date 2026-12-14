#!/usr/bin/env python3
"""
Ажил 4: synthetic хэрэглэгчийн өгөгдлийн чанарын шалгалт.
Ажиллуулах:  python3 check_data.py users.csv
Мөрийн дугаар: толгой мөр = 1, эхний өгөгдлийн мөр = 2 (Ажил 5-тай адил).
"""
import csv
import re
import sys
from collections import defaultdict

COLUMNS = ["name", "email", "age", "country", "role"]
EMAIL_RE = re.compile(r"^[A-Za-z0-9._%+-]+@[A-Za-z0-9-]+(\.[A-Za-z0-9-]+)*\.[A-Za-z]{2,}$")
# Зохиомол өгөгдөлд зөвхөн нөөцлөгдсөн (RFC 2606) домэйн — бодит хүний хаяг байхгүй
SAFE_DOMAINS = ("example.com", "example.org", "example.net")


def check(path):
    problems = []
    with open(path, encoding="utf-8", newline="") as f:
        reader = csv.reader(f)
        header = next(reader, None)
        if header != COLUMNS:
            problems.append(f"Мөр 1: толгой {header} — {COLUMNS} байх ёстой")
        rows = list(enumerate(reader, start=2))

    print(f"Мөрийн тоо: {len(rows)} (толгойг тооцохгүй)")
    if not rows:
        problems.append("Өгөгдлийн мөр алга")

    emails = defaultdict(list)
    for n, r in rows:
        if len(r) != len(COLUMNS):
            problems.append(f"Мөр {n}: {len(r)} багана — {len(COLUMNS)} байх ёстой")
            continue
        rec = dict(zip(COLUMNS, r))

        for col in COLUMNS:
            if rec[col].strip() == "":
                problems.append(f"Мөр {n}: {col} хоосон")

        email = rec["email"].strip()
        if email:
            if not EMAIL_RE.match(email):
                problems.append(f"Мөр {n}: email={email!r} — формат буруу")
            elif email.lower().split("@")[1] not in SAFE_DOMAINS:
                problems.append(f"Мөр {n}: email={email!r} — example.com/.org/.net биш (бодит хаяг байж болзошгүй)")
            emails[email.lower()].append(n)

        age = rec["age"].strip()
        if age:
            if not re.fullmatch(r"-?\d+", age):
                problems.append(f"Мөр {n}: age={age!r} — бүхэл тоо биш")
            elif not 0 < int(age) < 120:
                problems.append(f"Мөр {n}: age={age} — мужаас гадуур (0<age<120)")

    for email, ns in emails.items():
        if len(ns) > 1:
            problems.append(f"Мөр {', '.join(map(str, ns))}: {email} давхардсан")

    for p in problems:
        print(p)
    print(f"Нийт асуудал: {len(problems)}")
    return problems


if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit("Хэрэглээ: python3 check_data.py users.csv")
    check(sys.argv[1])
