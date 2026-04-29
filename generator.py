import random
import string


def generate_password(length: int, use_digits: bool, use_letters: bool, use_special: bool) -> str:
    """
    Генерирует случайный пароль из выбранного набора символов.

    Args:
        length: Длина пароля (допустимо 4–64).
        use_digits: Включать цифры (0-9).
        use_letters: Включать латинские буквы (a-Z).
        use_special: Включать спецсимволы (!@#...).

    Returns:
        str: Сгенерированный пароль.

    Raises:
        ValueError: Если длина вне диапазона [4, 64] или не выбран ни один тип символов.
    """
    if not (4 <= length <= 64):
        raise ValueError(f"Длина пароля должна быть от 4 до 64, получено: {length}")
    if not (use_digits or use_letters or use_special):
        raise ValueError("Необходимо выбрать хотя бы один тип символов")

    charset = ""
    if use_digits:
        charset += string.digits
    if use_letters:
        charset += string.ascii_letters
    if use_special:
        charset += string.punctuation

    return "".join(random.choices(charset, k=length))
