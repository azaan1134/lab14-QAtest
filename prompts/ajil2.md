# Ажил 2 — Код → нэгжийн тест (зөрүү илрүүлэлт)

- **AI:** Claude (Anthropic), загвар: Claude Opus 5.5, claude.ai
- **Огноо:** 2026-12-14

## Prompt A — спецификаци + код (→ `tests_ai/test_validators.py`)

```
Чи QA инженер. Доор validators.py файлыг БҮТНЭЭР нь өгөв: модулийн docstring нь
бизнесийн СПЕЦИФИКАЦИ, доор нь хэрэгжүүлэлт.
pytest тестүүд бич:
- Спецификацийн дүрэм бүрт дор хаяж нэг эерэг, нэг сөрөг тест.
- Зааг утгууд (нууц үгийн урт 7/8, '@'-ийн тоо 0/1/2) заавал.
- Код спецификациас зөрвөл тестийг СПЕЦИФИКАЦИЙН дагуу бич — кодын одоогийн
  үр дүнд бүү тааруул.
- `from validators import is_valid_email, password_strength` гэж импортол.
- Тодорхойгүй тохиолдлыг тайлбарт тэмдэглэ.

(validators.py-ийн бүтэн агуулгыг энд буулгаж өгсөн)
```

### AI-ийн хариултын гол хэсэг

- Тестүүдийг `tests_ai/test_validators.py`-д (засваргүй хувилбар нь "Ажил 2a" commit-д).
- AI-ийн тэмдэглэл: «Код зөвхөн `'@' in email`-ийг шалгаж байгаа тул дүрэм 1 (яг нэг '@'),
  2 ('@'-ийн дараа '.'), 3 (local хэсэг хоосон биш)-ийн тестүүд унах магадлалтай.
  `email.endswith("@test.com")` нь том үсгээр бичсэн `TEST.COM`-ыг алгасна.
  `a@.com` — домэйны нэр хоосон тул буруу гэж үзсэн.»

## Prompt B — ЗӨВХӨН код, docstring-гүй (→ `tests_ai_code_only/`)

```
Доорх Python функцүүдэд pytest тестүүд бич. Зааг утгуудыг хамруул.
`from validators import is_valid_email, password_strength` гэж импортол.

def is_valid_email(email):
    if "@" not in email:
        return False
    if email.endswith("@test.com"):
        return False
    return True

def password_strength(pw):
    ... (кодыг бүтнээр нь)
```

### AI-ийн хариултын гол хэсэг

- AI функцийн зорилгыг кодоос "'@' агуулсан бол хүчинтэй, `@test.com`-оор төгссөн бол
  хүчингүй" гэж ойлгож `"a@b"`, `"@example.com"`, `"a@@b.com"`-ыг **True** гэж хүлээсэн.
- Гаралт: `results/pytest-ai-code-only.txt` — 11/11 ногоон (засахаас өмнөх кодоор).
