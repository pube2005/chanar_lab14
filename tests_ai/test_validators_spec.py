"""
Лаб 14, Ажил 2 — validators.py-ийн спецификацид суурилсан pytest тестүүд.

Тест боловсруулсан AI загвар: Claude Sonnet 5.5 (Anthropic)

Хүлээгдэх үр дүнг кодын хэрэгжүүлэлтээс бус, зөвхөн docstring-ийн
спецификациас тодорхойлсон. xfail / skip ашиглаагүй тул спецификацийг
зөрчсөн хэрэгжүүлэлтэд харгалзах тестүүд ЗОРИУДААР УНАНА.

Ажиллуулах (төслийн язгуур хавтснаас):
    python -m pytest tests_ai/test_validators_spec.py -v
"""
import pytest

from validators import is_valid_email, password_strength


# ===================================================================
# is_valid_email
# ===================================================================

# ---- Positive: бүх шаардлага биелсэн ------------------------------
@pytest.mark.parametrize(
    "email",
    [
        "user@example.com",
        "a@b.co",                  # спецификацийн жишээ домэйн (b.co)
        "user@mail.example.com",   # олон цэгтэй домэйн
        "first.last@example.org",  # '@'-ийн өмнө цэгтэй
    ],
)
def test_email_valid_returns_true(email):
    assert is_valid_email(email) is True


# ---- Шаардлага 1: '@' яг НЭГ байх ---------------------------------
@pytest.mark.parametrize("email", ["userexample.com", "plainstring", ""])
def test_email_without_at_is_invalid(email):
    assert is_valid_email(email) is False


@pytest.mark.parametrize("email", ["a@b@c.com", "a@@b.co", "a@b.co@"])
def test_email_with_multiple_at_is_invalid(email):
    # Спец. 1: '@' яг нэг байх ёстой, нэгээс олон бол False
    assert is_valid_email(email) is False


# ---- Шаардлага 2: '@'-ийн дараа дор хаяж нэг '.' -------------------
@pytest.mark.parametrize("email", ["user@localhost", "user@com", "a@b"])
def test_email_domain_without_dot_is_invalid(email):
    assert is_valid_email(email) is False


def test_email_dot_only_before_at_is_invalid():
    # Цэг зөвхөн '@'-ийн ӨМНӨ байна, дараа нь байхгүй
    assert is_valid_email("a.b@c") is False


# ---- Шаардлага 3: '@'-ийн өмнөх хэсэг хоосон биш -------------------
@pytest.mark.parametrize("email", ["@b.co", "@example.com"])
def test_email_empty_local_part_is_invalid(email):
    assert is_valid_email(email) is False


def test_email_single_char_local_part_boundary_is_valid():
    # Хил: өмнөх хэсэг яг 1 тэмдэгт — хоосон биш тул хүчинтэй
    assert is_valid_email("x@b.co") is True


# ---- Шаардлага 4: test.com домэйныг хүлээж авахгүй -----------------
def test_email_test_com_domain_is_rejected():
    assert is_valid_email("user@test.com") is False


def test_email_test_com_rejected_even_with_other_valid_parts():
    assert is_valid_email("first.last@test.com") is False


@pytest.mark.parametrize(
    "email",
    [
        "user@mytest.com",      # домэйн нь mytest.com, test.com биш
        "user@test.com.au",     # домэйн нь test.com.au, test.com биш
        "user@test.org",        # өөр TLD
    ],
)
def test_email_similar_but_different_domain_is_valid(email):
    # Хил: test.com-той төстэй боловч өөр домэйн — хаахгүй
    assert is_valid_email(email) is True


# ---- Шаардлагуудын хослол ------------------------------------------
def test_email_empty_local_part_and_test_com_is_invalid():
    assert is_valid_email("@test.com") is False


# ---- Буцаах төрөл: "Бүгд биелвэл True, эс бөгөөс False" ------------
def test_email_returns_bool_type():
    assert isinstance(is_valid_email("a@b.co"), bool)
    assert isinstance(is_valid_email("bad"), bool)


# ===================================================================
# password_strength
# ===================================================================

# ---- 'weak': урт < 8 -----------------------------------------------
@pytest.mark.parametrize(
    "pw",
    [
        "",           # хоосон
        "a1",         # маш богино
        "abc123",     # 6, тоо+үсэгтэй ч богино
        "abcdefg",    # 7, зөвхөн үсэг
        "1234567",    # 7, зөвхөн тоо
        "abc1234",    # 7 (хил), тоо+үсэгтэй ч weak
    ],
)
def test_password_short_is_weak(pw):
    assert password_strength(pw) == "weak"


# ---- 'medium': урт >= 8, тоо ЭСВЭЛ үсэг дутуу ----------------------
@pytest.mark.parametrize(
    "pw",
    [
        "abcdefgh",    # 8 (хил), зөвхөн үсэг (тоо дутуу)
        "ABCDEFGH",    # зөвхөн том үсэг
        "12345678",    # 8 (хил), зөвхөн тоо (үсэг дутуу)
        "abcdefghijkl",  # урт, зөвхөн үсэг
        "1234567890123", # урт, зөвхөн тоо
        "!@#$%^&*",    # 8, ямар ч тоо/үсэггүй
    ],
)
def test_password_long_missing_digit_or_letter_is_medium(pw):
    assert password_strength(pw) == "medium"


# ---- 'strong': урт >= 8, дор хаяж нэг тоо БА нэг үсэг --------------
@pytest.mark.parametrize(
    "pw",
    [
        "abcd1234",         # 8 (хил), тоо+үсэг
        "abcdefg1",         # 8, нэг тоо
        "1bcdefgh",         # 8, нэг үсэг
        "ABCDEFG1",         # том үсэг + тоо
        "Passw0rdLongEnough",
        "abc123!@#xyz",     # тэмдэгттэй ч тоо+үсэг байгаа
    ],
)
def test_password_long_with_digit_and_letter_is_strong(pw):
    assert password_strength(pw) == "strong"


# ---- Урт 7 → 8 хилийн шилжилт --------------------------------------
def test_password_length_boundary_7_vs_8_same_chars_pattern():
    assert password_strength("abc1234") == "weak"     # 7
    assert password_strength("abc12345") == "strong"  # 8


# ---- Буцаах утга зөвхөн гурван утгын нэг ---------------------------
@pytest.mark.parametrize("pw", ["", "abcdefgh", "abcd1234", "x"])
def test_password_returns_only_allowed_labels(pw):
    assert password_strength(pw) in {"weak", "medium", "strong"}
