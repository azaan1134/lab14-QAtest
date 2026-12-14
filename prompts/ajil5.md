# Ажил 5 — Өгөгдлийн чанар (5б: AI-тай харьцуулалт)

- **AI:** Claude (Anthropic), загвар: Claude Opus 5.5, claude.ai
- **Огноо:** 2026-12-14
- `check_staff.py`-ийн дүрмүүд (5а) DATA_DICTIONARY.md-ээс гарсан. Энэ prompt нь 5б-ийн
  харьцуулалтад зориулагдсан. Өгөгдөл бүхэлдээ зохиомол тул AI-д өгсөн.

## Prompt

```
Доор өгөгдлийн толь (DATA_DICTIONARY.md) болон staff.csv-ийн толгой + эхний 10 мөр байна.
Энэ датасетэд зориулсан өгөгдлийн чанарын шалгах дүрмүүдийн жагсаалт гарга.
Дүрэм бүрийг ISO/IEC 25012-ийн хэмжүүртэй (Uniqueness, Completeness, Validity,
Consistency, Accuracy, Timeliness) холбо.

(DATA_DICTIONARY.md-ийг бүтнээр нь буулгаж өгсөн)
(staff.csv-ийн 1–11-р мөрийг буулгаж өгсөн)
```

## AI-ийн хариултын гол хэсэг (товчилсон)

| # | AI-ийн дүрэм | AI-ийн хэмжүүр |
|---|---|---|
| 1 | `staff_id` давтагдашгүй, `S`+5 орон | Uniqueness / Validity |
| 2 | Бүх талбараараа ижил мөр байхгүй | Uniqueness |
| 3 | Заавал талбарууд хоосон биш; `-`, `0`, `мэдээлэл байхгүй` нь хоосонтой адил | Completeness |
| 4 | `lastname`/`firstname` зөвхөн кирилл үсэг ба `-` | Validity |
| 5 | `unit_id` units.csv-д байх, `unit_name` түүнтэй таарах | Accuracy |
| 6 | `job_title`, `education` жагсаалтаас | Validity |
| 7 | `email` нэг хаяг, `локал@домэйн.tld` | Validity |
| 8 | `ext_phone` 4 орон, `room` 3 орон + кирилл жижиг үсэг | Validity |
| 9 | `hire_date`, `updated_at` YYYY-MM-DD, hire_date ≤ 2026-09-01 | Validity |
| 10 | `updated_at` < 2024-09-01 бол хуучирсан | Timeliness |
| 11 | `hire_date` ≤ `updated_at` | Consistency |
| 12 | Профессор/Дэд профессор бол education = Доктор | Consistency |
| 13 | `ext_phone` ажилтан бүрт давтагдашгүй | Uniqueness |
| 14 | И-мэйлийн локал хэсэг нэрийн латин галиглал + овгийн эхний үсэгтэй таарах (`oyuunchimeg.m`) | Consistency |
| 15 | `room`-ийн эхний орон (давхар) 1–5 | Validity |

AI-ийн тэмдэглэл: «Эхний 10 мөрөнд зөрчил харагдахгүй байна; дүрмүүдийг голчлон тольноос гаргав.»
