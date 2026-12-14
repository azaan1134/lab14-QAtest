# Ажил 3 — Self-healing ба семантик локатор

- **AI:** Claude (Anthropic), загвар: Claude Opus 5.5, claude.ai
- **Огноо:** 2026-12-14

## Prompt

```
Playwright тест маань `page.locator('#loginBtn')`-оор "Нэвтрэх" товчийг дардаг байсан.
UI шинэчлэгдээд id алга болж тест TimeoutError өгч байна. Шинэ хуудасны DOM:

<form class="auth-form">
  <div class="field"><input name="user_email" type="email" placeholder="И-мэйл хаяг"></div>
  <div class="field"><input name="user_password" type="password" placeholder="Нууц үг"></div>
  <button class="btn btn-primary" type="submit">Нэвтрэх</button>
</form>

Эвдэрсэн #loginBtn локаторын оронд шинэ локатор санал болго, итгэлцлийн үндэслэлээ
тайлбарла (яагаад энэ элемент мөн гэж үзэж байгаа, хэр найдвартай вэ).
```

## AI-ийн хариултын гол хэсэг

Санал болгосон локаторууд (итгэлцлийн дарааллаар):

1. `form button[type="submit"]:has-text("Нэвтрэх")` — **өндөр итгэлцэл**.
   Үндэслэл: хуучин элемент ч `type="submit"` товч байсан; формд ганц submit товч бий;
   харагдах текст "Нэвтрэх" нь хуучин товчийнхтой яг ижил. Гурван шинж давхцаж байна.
2. `button.btn-primary` — дунд. `btn-primary` бол загварын (CSS) класс, дизайн дахин
   өөрчлөгдөхөд солигдох магадлал өндөр.
3. `.auth-form > button` — бага. DOM-ын бүтцээс хамаарна (wrapper нэмэгдвэл эвдэрнэ).

Нэмэлт зөвлөмж: тогтвортой байдлын тулд `data-testid="login-submit"` нэмэх эсвэл
`getByRole('button', { name: 'Нэвтрэх' })` ашиглах.

## Оюутны шийдвэр

1-р саналыг `self-healing локатор` тестэд ашигласан (v1, v2 хоёуланд ажилладаг тул
`npx playwright test`-ийн анхдагч ажиллуулалтыг эвдэхгүй). `toHaveCount(1)` шалгалтыг
өөрөө нэмсэн — "healed" локатор олон элементэд таарвал тест унах ёстой.
