# Ажил 3 — AI Self-healing UI Testing

- AI туслах: Claude
- Загвар: Claude Sonnet 5.5
- Огноо: 2026-12-16
- Хэрэгсэл: Playwright 1.62.1
- Browser: Chromium

## Prompt

Чи Playwright автоматжуулсан тестийн QA инженер.

UI шинэчлэгдсэний дараа өмнө нь амжилттай ажиллаж байсан
Playwright тест локаторын өөрчлөлтөөс болж унасан.

### Хуучин HTML (V1)

```html
<!DOCTYPE html>
<html lang="mn">
<head><meta charset="utf-8"><title>Нэвтрэх — v1</title></head>
<body>
  <h1>Нэвтрэх</h1>
  <form>
    <input id="email" type="email" placeholder="И-мэйл">
    <input id="password" type="password" placeholder="Нууц үг">
    <button id="loginBtn" type="submit">Нэвтрэх</button>
  </form>
</body>
</html>
```

### Шинэ HTML (V2)

```html
<!DOCTYPE html>
<html lang="mn">
<head><meta charset="utf-8"><title>Нэвтрэх — v2 (шинэчилсэн дизайн)</title></head>
<body>
  <header><h1>Тавтай морил</h1></header>
  <main>
    <form class="auth-form">
      <div class="field"><input name="user_email" type="email" placeholder="И-мэйл хаяг"></div>
      <div class="field"><input name="user_password" type="password" placeholder="Нууц үг"></div>
      <button class="btn btn-primary" type="submit">Нэвтрэх</button>
    </form>
  </main>
</body>
</html>
```

### Одоогийн Playwright тест

```typescript
test(`id локатор — ${DEMO}`, async ({ page }) => {
  await page.goto(pageUrl(DEMO));
  await page.locator('#loginBtn').click();
});
```

### Бодит алдааны мэдээлэл

TimeoutError: locator.click: Timeout 10000ms exceeded.
Call log:
  - waiting for locator('#loginBtn')

V1: 1 passed
V2: 1 failed

### Даалгавар

1. Тест унасан үндсэн шалтгааныг тайлбарла.
2. Шинэ HTML-д тохирох гурван боломжит локатор санал болго.
3. Локатор бүрийн давуу болон сул талыг тайлбарла.
4. V2 дээр ажиллах хамгийн тохиромжтой локаторыг сонго.
5. Сонгосон локаторыг ашигласан Playwright TypeScript тестийн код бич.
6. Тестийн анхны зорилгыг өөрчлөхгүй.
7. HTML файлуудыг өөрчлөхгүй.
8. Timeout нэмэх, тест алгасах аргаар алдааг нуухгүй.
9. Зөвхөн өгсөн HTML болон алдааны мэдээлэлд үндэслэ.
10. Ашигласан AI загварын нэрийг бич.

## AI-ийн хариултын хураангуй

### Алдааны үндсэн шалтгаан

V2 хувилбарт loginBtn ID устсан тул анхны
#loginBtn локатор элемент олж чадахгүй болсон.

### AI-ийн санал болгосон локаторууд

| Хувилбар | Локатор | Давуу тал | Сул тал |
|---|---|---|---|
| A | getByRole('button', { name: 'Нэвтрэх' }) | ID, class-аас хамаарахгүй | Товчны нэр өөрчлөгдвөл эмзэг |
| B | form.auth-form button[type="submit"] | Текстээс хамаарахгүй | Class болон DOM бүтцээс хамаарна |
| C | .btn.btn-primary | Богино, энгийн | Дизайны өөрчлөлтөд эмзэг |

### AI-ийн сонгосон шийдэл

```typescript
test(`role локатор — ${DEMO}`, async ({ page }) => {
  await page.goto(pageUrl(DEMO));

  const loginButton = page.getByRole('button', {
    name: 'Нэвтрэх'
  });

  await loginButton.click();
});
```

AI нь A хувилбарыг хамгийн тохиромжтой гэж сонгосон.
AI өөрийн орчинд тестийг бодитоор ажиллуулаагүй.

## Хүний хяналт ба хэрэгжүүлэлт

AI-ийн санал болгосон B хувилбарыг CSS локаторын
тусдаа тест болгон хэрэгжүүлсэн.

A хувилбарыг семантик локаторын тест болгон хэрэгжүүлсэн.

Анхны ID локатортой тестийг харьцуулалтын зорилгоор
хэвээр хадгалсан.

C хувилбарыг дизайны классаас хэт хамааралтай
тул тусдаа тест болгон хэрэгжүүлээгүй.

HTML файлуудыг өөрчлөөгүй.
Timeout нэмээгүй.
Тест алгасаагүй.

## Бодит туршилтын үр дүн

| Туршилт | Үр дүн | Нийт хугацаа |
|---|---|---:|
| V1 baseline | 1 passed | 1.9s |
| V2 baseline | 1 failed | - |
| V2 AI CSS | 1 passed | 1.8s |
| V1 semantic | 1 passed | 1.1s |
| V2 semantic | 1 passed | 1.3s |
| V1 all | 2 passed, 1 failed | 12.3s |
| V2 all | 2 passed, 1 failed | 12.2s |

## Локаторын харьцуулалт

| Локатор | V1 | V2 |
|---|---|---|
| ID | PASS | FAIL |
| AI CSS | FAIL | PASS |
| Semantic | PASS | PASS |

## Нотолгооны файлууд

- [V1 baseline](../results/playwright-v1-before.txt)
- [V2 baseline](../results/playwright-v2-before.txt)
- [V2 AI CSS](../results/playwright-v2-ai.txt)
- [V1 semantic](../results/playwright-v1-semantic.txt)
- [V2 semantic](../results/playwright-v2-semantic.txt)
- [V1 all](../results/playwright-v1-all.txt)
- [V2 all](../results/playwright-v2-all.txt)
- [Playwright test source](../tests_pw/login.spec.ts)

## Дүгнэлт

ID локатор UI шинэчлэгдэхэд ажиллахгүй болсон.

AI-ийн санал болгосон CSS локатор V2 дээр амжилттай
ажилласан боловч V1 дээр ажиллаагүй.

Семантик локатор V1 болон V2 хоёуланд амжилттай
ажилласан тул энэ туршилтын хүрээнд хамгийн
тогтвортой шийдэл болох нь батлагдсан.

AI нь локатор засахад тусалсан боловч санал болгосон
шийдлийг хүний хяналт болон бодит тестээр баталгаажуулсан.

Энэ нь бүрэн автомат self-healing систем биш,
AI-ийн тусламжтай локатор засварлах туршилт юм.
