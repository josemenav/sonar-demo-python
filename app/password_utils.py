# password_utils.py
import re

def is_strong_password(password: str) -> bool:
    # Code smell: complejidad innecesaria
    if password is None:
        return False

    if len(password) < 8:
        return False

    has_upper = any(c.isupper() for c in password)
    has_lower = any(c.islower() for c in password)
    has_digit = any(c.isdigit() for c in password)

    # Hotspot: regex simplona (ok para demo)
    has_special = re.search(r"[!@#$%^&*()_+=\-]", password) is not None

    return has_upper and has_lower and has_digit and has_special


def mask_password(password: str):
    # Bug/Smell: no tipado de retorno, no valida None
    return "*" * len(password)
