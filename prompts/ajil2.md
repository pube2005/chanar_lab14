# Ажил 2 — AI Unit Testing

## Туршилт A — Code-only

- AI туслах: Claude
- Загвар: Claude Sonnet 5.5
- Огноо: 2026-12-16

### Prompt

Чи программ хангамжийн QA инженер.

Доор өгсөн Python кодын одоогийн хэрэгжүүлэлтэд үндэслэн pytest нэгжийн тестүүд боловсруул.

Шаардлага:

- Зөвхөн өгсөн кодод үндэслэ.
- Өгөгдөөгүй бизнесийн шаардлага зохиохгүй.
- Positive, negative, boundary нөхцөлүүдийг хамруул.
- Хоёр функцийг хоёуланг нь тестэл.
- Тест бүрийн хүлээгдэх үр дүнг тодорхой бич.
- validators.py файлыг өөрчлөхгүй.
- Шууд ажиллуулах боломжтой pytest код гарга.
- Ашигласан AI загварын нэрийг бич.

Python код:

### AI-д өгсөн Python код

```python
def is_valid_email(email):
    if "@" not in email:
        return False
    if email.endswith("@test.com"):
        return False
    return True


def password_strength(pw):
    if len(pw) < 8:
        return "weak"
    has_digit = any(c.isdigit() for c in pw)
    has_alpha = any(c.isalpha() for c in pw)
    if has_digit and has_alpha:
        return "strong"
    return "medium"
```

### Нэмэлт заавар

Дээрх нь validators.py файлын одоогийн хэрэгжүүлэлт юм.

Импорт:

from validators import is_valid_email, password_strength

Тестийн файлын байршил:

tests_ai_code_only/test_validators.py

Өмнөх prompt-ын шаардлагын дагуу pytest тестүүдийг бүтнээр нь боловсруул. Эх кодыг өөрчлөхгүй.

### AI-ийн хариултын хураангуй

Claude Sonnet 5.5 нь 46 тест үүсгэсэн.

- is_valid_email: 20 тест.
- password_strength: 26 тест.
- Positive, negative, boundary нөхцөлүүдийг хамруулсан.
- Кодын одоогийн хэрэгжүүлэлтэд үндэслэсэн.
- validators.py файлыг өөрчлөөгүй.
- a@b болон @ оролтыг хүчинтэй гэж үзсэн.
- Зарим тест кодын буруу зан үйлийг баталгаажуулсан.

AI-ийн үүсгэсэн бүрэн тестийн кодыг тусдаа файлд хадгалсан.

### Үүсгэсэн тестийн файл

[Code-only tests](../tests_ai_code_only/test_validators.py)

### Бодит үр дүн

- Нийт тест: 46
- PASS: 46
- FAIL: 0
- Хугацаа: 0.10 секунд

[Тестийн бодит гаралт](../results/pytest-ai-code-only.txt)

## Туршилт B — Specification-based

- AI туслах: Claude
- Загвар: Claude Sonnet 5.5
- Огноо: 2026-12-16

### Prompt

Чи программ хангамжийн чанарын баталгааны QA инженер.

Доор өгсөн validators.py файлын docstring болон спецификацид үндэслэн pytest нэгжийн тестүүд боловсруул.

Шаардлага:

- Хүлээгдэх үр дүнг кодын одоогийн хэрэгжүүлэлтээс бус, спецификациас тодорхойл.
- is_valid_email болон password_strength функцийг хоёуланг нь тестэл.
- Positive, negative, boundary нөхцөлүүдийг хамруул.
- Спецификацийн шаардлага бүрийг дор хаяж нэг тестээр шалга.
- Код болон спецификацийн зөрүүг илрүүлэх тестүүдийг оруул.
- Спецификацид байхгүй шаардлага зохиохгүй.
- Унах боломжтой тестүүдийг зориудаар алгасахгүй.
- xfail болон skip ашиглахгүй.
- validators.py файлыг өөрчлөхгүй.
- Шууд ажиллуулах боломжтой pytest файл гарга.
- Ашигласан AI загварын нэрийг бич.

Импорт:

from validators import is_valid_email, password_strength

Тестийн файлын нэр:

test_validators_spec.py

Тестийн файлын байршил:

tests_ai/test_validators_spec.py

Доорх нь validators.py файлын бүрэн агуулга:

### AI-д өгсөн спецификаци болон Python код

```python
"""
Лаб 14, Ажил 2-ын бай модуль.

СПЕЦИФИКАЦИ (бизнесийн шаардлага):
  is_valid_email(email):
    1. '@' тэмдэгт яг НЭГ байх ёстой.
    2. '@'-ийн ДАРААХ хэсэгт дор хаяж нэг '.' байх ёстой (домэйн: b.co г.м).
    3. '@'-ийн өмнөх хэсэг хоосон биш байх ёстой.
    4. test.com домэйныг (дотоод тестийн домэйн тул) хүлээж авахгүй.
    Бүгд биелвэл True, эс бөгөөс False.

  password_strength(pw):
    'weak'   — урт < 8
    'medium' — урт >= 8, гэхдээ тоо ЭСВЭЛ үсэг дутуу
    'strong' — урт >= 8, дор хаяж нэг тоо БА нэг үсэгтэй

АНХААР: Хэрэгжүүлэлт спецификациас зөрсөн байж болно —
AI-гаар тест бичүүлээд аль нь буруугаа олох нь таны ажил.
"""


def is_valid_email(email):
    if "@" not in email:
        return False
    if email.endswith("@test.com"):
        return False
    return True


def password_strength(pw):
    if len(pw) < 8:
        return "weak"
    has_digit = any(c.isdigit() for c in pw)
    has_alpha = any(c.isalpha() for c in pw)
    if has_digit and has_alpha:
        return "strong"
    return "medium"

```

### AI-ийн хариултын хураангуй

Claude Sonnet 5.5 нь спецификацид үндэслэн 47 тест үүсгэсэн.

- PASS: 38
- FAIL: 9
- xfail болон skip ашиглаагүй.
- validators.py файлыг өөрчлөөгүй.

Илэрсэн согогууд:

| ID | Согог | Унасан тест |
|---|---|---:|
| BUG-01 | @ тэмдэгтийн тоог шалгадаггүй | 3 |
| BUG-02 | Домэйн дэх цэгийг шалгадаггүй | 4 |
| BUG-03 | Local part хоосон эсэхийг шалгадаггүй | 2 |

password_strength функцийн бүх тест амжилттай давсан.

AI-ийн үүсгэсэн бүрэн тестийн кодыг тусдаа файлд хадгалсан.

### Үүсгэсэн тестийн файл

[Specification-based tests](../tests_ai/test_validators_spec.py)

### Бодит үр дүн

- Нийт тест: 47
- PASS: 38
- FAIL: 9
- Хугацаа: 0.14 секунд

[Тестийн бодит гаралт](../results/pytest-ai-spec.txt)

## Харьцуулалт

| Үзүүлэлт | Code-only | Specification-based |
|---|---:|---:|
| Нийт тест | 46 | 47 |
| PASS | 46 | 38 |
| FAIL | 0 | 9 |
| Амжилтын хувь | 100% | 80.85% |
| Илрүүлсэн согог | 0 | 3 |

## Дүгнэлт

Code-only тест нь кодын одоогийн хэрэгжүүлэлтийг
баталгаажуулсан боловч бизнесийн шаардлагын
зөрүүг илрүүлээгүй.

Specification-based тест нь 9 амжилтгүй тестээр
дамжуулан 3 төрлийн согог илрүүлсэн.

AI-д бизнесийн шаардлага болон спецификацийг
өгөх нь тестийн чанарыг сайжруулахад чухал юм.

Туршилтын явцад validators.py файлыг өөрчлөөгүй.
