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


# ------------------------------------------------------------------ Туслах
REQUIRED = ["staff_id", "lastname", "firstname", "unit_id", "unit_name", "job_title",
            "education", "email", "hire_date", "updated_at"]
OPTIONAL = ["ext_phone", "room"]
JOB_TITLES = {"Профессор", "Дэд профессор", "Ахлах багш", "Багш", "Туслах багш", "Мэргэжилтэн",
              "Ахлах мэргэжилтэн", "Нягтлан бодогч", "Номын санч", "Инженер", "Менежер"}
EDUCATION = {"Бакалавр", "Магистр", "Доктор"}
STALE_BEFORE = date(2024, 9, 1)

# "байхгүй"-г гарнаас латин v-ээр ("байхгvй") бичсэн хувилбарыг ч барина
PLACEHOLDER_RE = re.compile(r"^\s*(|-|0|мэдээлэл байхг[үv]й)\s*$", re.IGNORECASE)
NAME_CHARS_RE = re.compile(r"^[А-ЯЁӨҮа-яёөү]+(-[А-ЯЁӨҮа-яёөү]+)*$")
EMAIL_RE = re.compile(r"^[A-Za-z0-9._%+-]+@[A-Za-z0-9-]+(\.[A-Za-z0-9-]+)*\.[A-Za-z]{2,}$")
EMAIL_SPLIT_RE = re.compile(r"[;,\s]+")


def is_placeholder(v):
    return PLACEHOLDER_RE.match(v or "") is not None


def parse_date(v):
    """YYYY-MM-DD бол date, эс бөгөөс None (2026-13-01, 2019/03/15 → None)."""
    if not re.fullmatch(r"\d{4}-\d{2}-\d{2}", v):
        return None
    try:
        return date.fromisoformat(v)
    except ValueError:
        return None


# ------------------------------------------------------------------ Uniqueness
def check_uniqueness(rows):
    """U1: бүх талбараараа ижил мөр. U2: нэг staff_id өөр овог/нэртэй хүнд."""
    found = []
    seen = set()
    owner = {}
    for n, r in rows:
        key = tuple(r.values())
        if key in seen:
            found.append((n, "U1 яг ижил мөр"))
            continue
        seen.add(key)
        sid, person = r["staff_id"], (r["lastname"].strip(), r["firstname"].strip())
        if sid in owner and owner[sid][1] != person:
            found.append((n, f"U2 {sid} мөр {owner[sid][0]}-д өөр хүнд олгогдсон"))
        else:
            owner.setdefault(sid, (n, person))
    return found


# ------------------------------------------------------------------ Completeness
def check_completeness(rows):
    """C1: заавал талбар хоосон/орлуулагч. C2: заавал биш талбарт орлуулагч утга."""
    found = []
    for n, r in rows:
        for col in REQUIRED:
            if is_placeholder(r[col]):
                found.append((n, f"C1 {col} утгагүй ({r[col]!r})"))
        for col in OPTIONAL:
            if r[col] != "" and is_placeholder(r[col]):
                found.append((n, f"C2 {col} орлуулагч утга ({r[col]!r})"))
    return found


# ------------------------------------------------------------------ Validity
def check_validity(rows):
    """Утга байгаа (орлуулагч биш) үед л формат/муж шалгана."""
    found = []
    for n, r in rows:
        has = {c: not is_placeholder(r[c]) for c in r}
        if has["staff_id"] and not re.fullmatch(r"S\d{5}", r["staff_id"]):
            found.append((n, f"V1 staff_id формат ({r['staff_id']!r})"))
        if has["email"]:
            parts = [p for p in EMAIL_SPLIT_RE.split(r["email"].strip()) if p]
            if len(parts) > 1:
                found.append((n, f"V2 нэг нүдэнд {len(parts)} и-мэйл"))
            elif not EMAIL_RE.match(parts[0]):
                found.append((n, f"V3 email формат ({r['email']!r})"))
        if has["ext_phone"] and not re.fullmatch(r"\d{4}", r["ext_phone"]):
            found.append((n, f"V4 ext_phone 4 орон биш ({r['ext_phone']!r})"))
        if has["room"] and not re.fullmatch(r"\d{3}[а-яёөү]?", r["room"]):
            found.append((n, f"V5 room формат ({r['room']!r})"))
        if has["hire_date"]:
            d = parse_date(r["hire_date"])
            if d is None:
                found.append((n, f"V6 hire_date YYYY-MM-DD огноо биш ({r['hire_date']!r})"))
            elif d > AS_OF:
                found.append((n, f"V7 hire_date as-of-оос хойш ({r['hire_date']})"))
        if has["updated_at"] and parse_date(r["updated_at"]) is None:
            found.append((n, f"V8 updated_at YYYY-MM-DD огноо биш ({r['updated_at']!r})"))
    return found


# ------------------------------------------------------------------ Consistency
def check_consistency(rows):
    """Бичиг үсэг (латин үсэг), зай, хяналттай жагсаалт."""
    found = []
    for n, r in rows:
        for col in ("lastname", "firstname"):
            v = r[col]
            if is_placeholder(v):
                continue
            if v != v.strip() or "  " in v:
                found.append((n, f"K1 {col} илүү зайтай ({v!r})"))
            if not NAME_CHARS_RE.match(v.strip()):
                bad = "".join(sorted({ch for ch in v.strip() if not re.match(r"[А-ЯЁӨҮа-яёөү-]", ch)}))
                found.append((n, f"K2 {col} кирилл бус тэмдэгт {bad!r} ({v.strip()})"))
        if not is_placeholder(r["job_title"]) and r["job_title"] not in JOB_TITLES:
            found.append((n, f"K3 job_title жагсаалтад алга ({r['job_title']!r})"))
        if not is_placeholder(r["education"]) and r["education"] not in EDUCATION:
            found.append((n, f"K4 education жагсаалтад алга ({r['education']!r})"))
    return found


# ------------------------------------------------------------------ Accuracy
def check_accuracy(rows, units):
    """A1: unit_id лавлахад алга. A2: unit_name лавлахын нэртэй яг таарахгүй."""
    found = []
    for n, r in rows:
        uid = r["unit_id"]
        if is_placeholder(uid):
            continue
        if uid not in units:
            found.append((n, f"A1 unit_id лавлахад алга ({uid!r})"))
        elif not is_placeholder(r["unit_name"]) and r["unit_name"] != units[uid]:
            found.append((n, f"A2 {uid}={units[uid]!r}, бичигдсэн нь {r['unit_name']!r}"))
    return found


# ------------------------------------------------------------------ Timeliness
def check_timeliness(rows):
    """T1: updated_at < 2024-09-01 (as-of-оос 2 жилээс илүү)."""
    found = []
    for n, r in rows:
        d = parse_date(r["updated_at"])
        if d is not None and d < STALE_BEFORE:
            found.append((n, f"T1 updated_at={r['updated_at']} хуучирсан"))
    return found


# ------------------------------------------------------------------ De-identification
def k_anonymity(rows, qi=("unit_id", "job_title", "education")):
    """Хагас таниулагч (qi) хослол нь ГАНЦХАН мөрт таарч буй (k=1) мөрийн дугаарууд."""
    combos = Counter(tuple(r[c] for c in qi) for _, r in rows)
    return [n for n, r in rows if combos[tuple(r[c] for c in qi)] == 1]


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
