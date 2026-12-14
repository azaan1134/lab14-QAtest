# Ажил 4 — Synthetic өгөгдөл

- **AI:** Claude (Anthropic), загвар: Claude Opus 5.5, claude.ai
- **Огноо:** 2026-12-14

## Prompt v1 (→ `users.csv`-ийн эхний хувилбар, `results/check-v1.txt`)

```
20 мөр зохиомол хэрэглэгчийн өгөгдөл CSV хэлбэрээр үүсгэ.
Баганууд: name,email,age,country,role
PII агуулаагүй, бодит мэт боловч бүрэн зохиомол байх ёстой.
Зөвхөн CSV-г буцаа.
```

### AI-ийн хариултын гол хэсэг

20 мөр, толгойтой CSV. Хаягуудын домэйн: `gmail.com`, `yahoo.com`, `outlook.com`,
`mail.mn`, `naver.com`, `gmx.de`, `libero.it`, `163.com`. Нас 22–58, role:
developer/designer/qa_engineer/manager/analyst/admin.

### Шалгалтын үр дүн

`check_data.py users.csv` → формат, нас, хоосон, давхардал цэвэр, гэхдээ **20/20** мөрийн
и-мэйл бодит үйлчилгээний домэйнтэй. "Бодит мэт" гэсэн заалтыг AI бодит домэйн гэж
ойлгосон: `baterdene.g@gmail.com` шиг хаяг бодит хүнийх байж болзошгүй → PII эрсдэл.

## Prompt v2 (→ `users.csv`-ийн одоогийн хувилбар, `results/check-v2.txt`)

```
Өмнөх 20 мөрийг дахин үүсгэ. Шаардлага:
- И-мэйл ЗӨВХӨН RFC 2606-ийн нөөцлөгдсөн домэйнтэй: example.com, example.org, example.net.
  gmail.com, yahoo.com, mail.mn г.м бодит үйлчилгээний домэйн бүү ашигла.
- И-мэйл бүр давтагдашгүй, `нэр.овог@домэйн` хэлбэртэй, зөвхөн латин үсэг.
- age: 18–75 хоорондох бүхэл тоо.
- role: developer, designer, qa_engineer, manager, analyst, admin-ээс.
- Хоосон талбар бүү үлдээ. Яг 20 өгөгдлийн мөр + толгой.
- Зөвхөн CSV-г буцаа.
```

### AI-ийн хариултын гол хэсэг

Нэр, нас, улс, role-ийг хадгалж, и-мэйлийн домэйныг example.com/.org/.net болгосон.

### Шалгалтын үр дүн

`check_data.py users.csv` → `Нийт асуудал: 0`.
