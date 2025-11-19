import pytest
from sanitize_input import sanitize_input


def test_sanitize_input_basic():
    # Kontrollerar att funktionen tar bort blanksteg
    assert sanitize_input("  Hello  ") == "hello"

def test_sanitize_input_removes_dangerous_chars():
    # Kontrollerar att funktionen tar bort farliga tecken
    assert sanitize_input("DROP TABLE;") == "drop table"
    assert sanitize_input("--comment") == "comment"
    assert sanitize_input("Oskar's PC") == "oskars pc"

def test_sanitize_input_type_check():
    # Kontrollerar att funktionen kastar TypeError om indata inte är sträng
    with pytest.raises(TypeError):
        sanitize_input(123)