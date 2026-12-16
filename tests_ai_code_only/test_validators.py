"""
Unit tests for validators.py (is_valid_email, password_strength).

Тест нь validators.py-ийн ОДООГИЙН хэрэгжүүлэлтэд (as-is) үндэслэсэн.
Бизнесийн нэмэлт шаардлага зохиоогүй. Эх кодыг өөрчлөөгүй.

AI загвар: Claude Sonnet 5.5

Ажиллуулах (төслийн root-оос):
    python -m pytest tests_ai_code_only/test_validators.py -v
"""

import pytest

from validators import is_valid_email, password_strength


# =====================================================================
# is_valid_email
# Логик: "@" байхгүй -> False; "@test.com"-оор төгсвөл -> False; бусад -> True
# =====================================================================

class TestIsValidEmailPositive:
    @pytest.mark.parametrize(
        "email",
        [
            "user@example.com",
            "first.last@mail.org",
            "user+tag@gmail.com",
            "a@b",
        ],
    )
    def test_email_with_at_and_not_test_domain_returns_true(self, email):
        # Хүлээгдэх үр дүн: "@" агуулсан, "@test.com"-оор төгсөөгүй -> True
        assert is_valid_email(email) is True


class TestIsValidEmailNegative:
    @pytest.mark.parametrize(
        "email",
        [
            "userexample.com",
            "plainstring",
            "test.com",
            "",
        ],
    )
    def test_email_without_at_returns_false(self, email):
        # Хүлээгдэх үр дүн: "@" байхгүй -> False
        assert is_valid_email(email) is False

    @pytest.mark.parametrize(
        "email",
        [
            "user@test.com",
            "@test.com",
            "user@@test.com",
        ],
    )
    def test_email_ending_with_at_test_com_returns_false(self, email):
        # Хүлээгдэх үр дүн: "@test.com"-оор төгссөн -> False
        assert is_valid_email(email) is False

    @pytest.mark.parametrize("bad_input", [None, 123, 12.5])
    def test_non_string_input_raises_type_error(self, bad_input):
        # Хүлээгдэх үр дүн: str биш утга дээр `"@" not in email` -> TypeError
        with pytest.raises(TypeError):
            is_valid_email(bad_input)


class TestIsValidEmailBoundary:
    def test_only_at_sign_returns_true(self):
        # Хүлээгдэх үр дүн: код зөвхөн "@" байгаа эсэхийг шалгадаг тул "@" -> True
        assert is_valid_email("@") is True

    def test_uppercase_test_domain_is_not_blocked(self):
        # Хүлээгдэх үр дүн: endswith нь том/жижиг үсэг ялгадаг -> "@TEST.COM" -> True
        assert is_valid_email("user@TEST.COM") is True

    def test_subdomain_of_test_com_is_not_blocked(self):
        # Хүлээгдэх үр дүн: "@test.com"-оор төгсөөгүй ("." өмнө нь) -> True
        assert is_valid_email("user@sub.test.com") is True

    def test_domain_containing_test_com_as_suffix_without_at_is_not_blocked(self):
        # Хүлээгдэх үр дүн: "mytest.com" нь "@test.com"-оор төгсөөгүй -> True
        assert is_valid_email("user@mytest.com") is True

    def test_test_com_followed_by_extra_chars_is_not_blocked(self):
        # Хүлээгдэх үр дүн: "@test.com.au" "@test.com"-оор төгсөөгүй -> True
        assert is_valid_email("user@test.com.au") is True

    def test_trailing_space_after_test_com_is_not_blocked(self):
        # Хүлээгдэх үр дүн: төгсгөлд зай байвал endswith таарахгүй -> True
        assert is_valid_email("user@test.com ") is True


# =====================================================================
# password_strength
# Логик: len < 8 -> "weak"; үсэг+тоо хоёулаа -> "strong"; бусад -> "medium"
# =====================================================================

class TestPasswordStrengthPositive:
    @pytest.mark.parametrize("pw", ["abcd1234", "Password1", "a1b2c3d4e5"])
    def test_length_8_plus_with_letter_and_digit_returns_strong(self, pw):
        # Хүлээгдэх үр дүн: урт >= 8, үсэг ба тоо хоёулаа бий -> "strong"
        assert password_strength(pw) == "strong"

    @pytest.mark.parametrize("pw", ["abcdefgh", "ABCDEFGHIJ"])
    def test_length_8_plus_letters_only_returns_medium(self, pw):
        # Хүлээгдэх үр дүн: урт >= 8, зөвхөн үсэг -> "medium"
        assert password_strength(pw) == "medium"

    @pytest.mark.parametrize("pw", ["12345678", "9876543210"])
    def test_length_8_plus_digits_only_returns_medium(self, pw):
        # Хүлээгдэх үр дүн: урт >= 8, зөвхөн тоо -> "medium"
        assert password_strength(pw) == "medium"


class TestPasswordStrengthNegative:
    @pytest.mark.parametrize("pw", ["", "a", "abc123", "a1", "1234567", "abcdefg"])
    def test_length_below_8_returns_weak(self, pw):
        # Хүлээгдэх үр дүн: урт < 8 бол үсэг/тооноос үл хамааран -> "weak"
        assert password_strength(pw) == "weak"

    def test_short_password_with_letter_and_digit_is_still_weak(self):
        # Хүлээгдэх үр дүн: "abc1234" (7 тэмдэгт) үсэг+тоотой ч -> "weak"
        assert password_strength("abc1234") == "weak"

    @pytest.mark.parametrize("bad_input", [None, 12345678])
    def test_non_string_input_raises_type_error(self, bad_input):
        # Хүлээгдэх үр дүн: len() дуудахад TypeError
        with pytest.raises(TypeError):
            password_strength(bad_input)


class TestPasswordStrengthBoundary:
    def test_length_7_with_letter_and_digit_returns_weak(self):
        # Хүлээгдэх үр дүн: 7 тэмдэгт (хил доогуур) -> "weak"
        pw = "abcd123"
        assert len(pw) == 7
        assert password_strength(pw) == "weak"

    def test_length_8_with_letter_and_digit_returns_strong(self):
        # Хүлээгдэх үр дүн: яг 8 тэмдэгт (хил дээр) -> "strong"
        pw = "abcd1234"
        assert len(pw) == 8
        assert password_strength(pw) == "strong"

    def test_length_8_letters_only_returns_medium(self):
        # Хүлээгдэх үр дүн: яг 8 тэмдэгт, зөвхөн үсэг -> "medium"
        pw = "abcdefgh"
        assert len(pw) == 8
        assert password_strength(pw) == "medium"

    def test_length_8_symbols_only_returns_medium(self):
        # Хүлээгдэх үр дүн: 8 тэмдэгт, үсэг ч тоо ч байхгүй -> "medium"
        assert password_strength("!@#$%^&*") == "medium"

    def test_length_8_spaces_only_returns_medium(self):
        # Хүлээгдэх үр дүн: 8 зай (үсэг/тоо үгүй) -> "medium"
        assert password_strength(" " * 8) == "medium"

    def test_symbols_do_not_count_as_digit_or_alpha(self):
        # Хүлээгдэх үр дүн: үсэг + тусгай тэмдэгт (тоогүй) -> "medium"
        assert password_strength("abcdefg!") == "medium"

    def test_letter_digit_and_symbol_returns_strong(self):
        # Хүлээгдэх үр дүн: үсэг + тоо (+ тэмдэгт) -> "strong"
        assert password_strength("abcde1!!") == "strong"

    def test_space_counts_toward_length(self):
        # Хүлээгдэх үр дүн: зай урт руу тоологдоно; "abcd 123" = 8, үсэг+тоо -> "strong"
        pw = "abcd 123"
        assert len(pw) == 8
        assert password_strength(pw) == "strong"

    def test_cyrillic_letters_count_as_alpha(self):
        # Хүлээгдэх үр дүн: str.isalpha() кирилл үсэгт True -> "паролььь1" -> "strong"
        assert password_strength("паролььь1") == "strong"

    def test_very_long_letters_only_returns_medium(self):
        # Хүлээгдэх үр дүн: урт дээд хязгааргүй; зөвхөн үсэг -> "medium"
        assert password_strength("a" * 1000) == "medium"
