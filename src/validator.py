# validator.py
# Проверка логина и пароля при регистрации из ЛР1.

import re
from blacklist import BLACKLISTED_LOGINS

PHONE_RE = re.compile(r"^\+\d-\d{3}-\d{3}-\d{4}$")
EMAIL_RE = re.compile(r"^[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}$")
USERNAME_RE = re.compile(r"^[A-Za-z0-9_]{5,}$")
PASSWORD_OK_RE = re.compile(r"^[А-Яа-яЁё0-9!@#$%^&*()_\-+=.,:;?/\\|{}\[\]<>~`\"']+$")


def validate_login(login):
    if login is None or login == "":
        return "Логин не может быть пустым."

    is_phone = PHONE_RE.match(login)
    is_email = EMAIL_RE.match(login)

    if not is_phone and not is_email:
        if login.startswith("+"):
            return "Неверный формат телефона. Ожидается +x-xxx-xxx-xxxx."
        if "@" in login:
            return "Неверный формат email."
        if len(login) < 5:
            return "Логин-строка должен содержать минимум 5 символов."
        if not USERNAME_RE.match(login):
            return "Логин-строка может содержать только латиницу, цифры и '_'."

    if login.lower() in BLACKLISTED_LOGINS:
        return "Такой логин запрещён (чёрный список)."

    return None


def validate_password(password):
    if password is None or password == "":
        return "Пароль не может быть пустым."
    if len(password) < 7:
        return "Пароль должен содержать минимум 7 символов."
    if not PASSWORD_OK_RE.match(password):
        return "Пароль может содержать только кириллицу, цифры и спецсимволы."
    if not re.search(r"[А-ЯЁ]", password):
        return "Пароль должен содержать хотя бы одну заглавную букву."
    if not re.search(r"[а-яё]", password):
        return "Пароль должен содержать хотя бы одну строчную букву."
    if not re.search(r"\d", password):
        return "Пароль должен содержать хотя бы одну цифру."
    if not re.search(r"[!@#$%^&*()_\-+=.,:;?/\\|{}\[\]<>~`\"']", password):
        return "Пароль должен содержать хотя бы один спецсимвол."
    return None


def validate_registration(login, password, password_confirm):
    error = validate_login(login)
    if error:
        return False, error
    error = validate_password(password)
    if error:
        return False, error
    if password != password_confirm:
        return False, "Пароль и подтверждение пароля не совпадают."
    return True, ""