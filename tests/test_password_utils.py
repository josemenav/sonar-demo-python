from app.password_utils import is_strong_password, mask_password

def test_strong_password_true():
    assert is_strong_password("Abcdef1!") is True

def test_strong_password_false_short():
    assert is_strong_password("Ab1!") is False

def test_mask_password():
    assert mask_password("secret") == "******"
