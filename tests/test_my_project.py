import sys, os, unittest

sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "src")))
from validator import validate_registration


class TestValidator(unittest.TestCase):
    # успех
    def test_phone_ok(self):        self.assertTrue(validate_registration("+7-999-123-4567", "Пароль12!", "Пароль12!")[0])
    def test_email_ok(self):        self.assertTrue(validate_registration("user@mail.ru", "Пароль12!", "Пароль12!")[0])
    def test_username_ok(self):     self.assertTrue(validate_registration("ivan_01", "Пароль12!", "Пароль12!")[0])
    def test_login_5_chars(self):   self.assertTrue(validate_registration("abcde", "Пароль12!", "Пароль12!")[0])

    # ошибки
    def test_login_empty(self):     self.assertIn("пустым", validate_registration("", "Пароль12!", "Пароль12!")[1])
    def test_phone_bad(self):       self.assertIn("телефона", validate_registration("+79991234567", "Пароль12!", "Пароль12!")[1])
    def test_email_bad(self):       self.assertIn("email", validate_registration("user@mail", "Пароль12!", "Пароль12!")[1])
    def test_login_short(self):     self.assertIn("5 символов", validate_registration("ivan", "Пароль12!", "Пароль12!")[1])
    def test_login_bad_char(self):  self.assertIn("латиницу", validate_registration("ivan-01", "Пароль12!", "Пароль12!")[1])
    def test_blacklist(self):       self.assertIn("чёрный список", validate_registration("admin", "Пароль12!", "Пароль12!")[1])
    def test_blacklist_upper(self): self.assertIn("чёрный список", validate_registration("ADMIN", "Пароль12!", "Пароль12!")[1])

    # пароль
    def test_password_ok(self):     self.assertTrue(validate_registration("ivan_01", "Пароль12!", "Пароль12!")[0])
    def test_password_empty(self):  self.assertIn("пустым", validate_registration("ivan_01", "", "")[1])
    def test_password_short(self):  self.assertIn("7 символов", validate_registration("ivan_01", "Пар1!", "Пар1!")[1])
    def test_password_latin(self):  self.assertIn("кириллицу", validate_registration("ivan_01", "Password1!", "Password1!")[1])
    def test_no_upper(self):        self.assertIn("заглавную", validate_registration("ivan_01", "пароль1!", "пароль1!")[1])
    def test_no_lower(self):        self.assertIn("строчную", validate_registration("ivan_01", "ПАРОЛЬ1!", "ПАРОЛЬ1!")[1])
    def test_no_digit(self):        self.assertIn("цифру", validate_registration("ivan_01", "Пароль!", "Пароль!")[1])
    def test_no_special(self):      self.assertIn("спецсимвол", validate_registration("ivan_01", "Пароль12", "Пароль12")[1])
    def test_password_7_chars(self):self.assertTrue(validate_registration("ivan_01", "Пар1ль!", "Пар1ль!")[0])

    def test_passwords_match(self): self.assertTrue(validate_registration("ivan_01", "Пароль12!", "Пароль12!")[0])
    def test_passwords_diff(self):  self.assertIn("не совпадают", validate_registration("ivan_01", "Пароль12!", "Пароль99!")[1])
    def test_confirm_empty(self):   self.assertIn("не совпадают", validate_registration("ivan_01", "Пароль12!", "")[1])
    def test_both_invalid(self):    self.assertFalse(validate_registration("a", "1", "1")[0])


if __name__ == "__main__":
    unittest.main()