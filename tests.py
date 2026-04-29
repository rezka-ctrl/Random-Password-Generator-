import unittest
import os
import json

from generator import generate_password
from storage import load_history, save_history

_TEST_FILE = "history.json"


class TestGeneratePassword(unittest.TestCase):
    """Тесты функции генерации паролей."""

    def test_correct_length(self):
        """Длина сгенерированного пароля равна заданной (позитивный)."""
        for n in (4, 12, 32, 64):
            with self.subTest(n=n):
                self.assertEqual(len(generate_password(n, True, True, True)), n)

    def test_digits_only_charset(self):
        """Пароль с digits=True содержит только цифры (позитивный)."""
        import string
        pwd = generate_password(20, True, False, False)
        self.assertTrue(all(c in string.digits for c in pwd))

    def test_letters_only_charset(self):
        """Пароль с letters=True содержит только буквы (позитивный)."""
        import string
        pwd = generate_password(20, False, True, False)
        self.assertTrue(all(c in string.ascii_letters for c in pwd))

    def test_no_charset_raises(self):
        """ValueError при отсутствии выбранных символов (негативный)."""
        with self.assertRaises(ValueError):
            generate_password(12, False, False, False)

    def test_length_too_small_raises(self):
        """ValueError при длине < 4 (негативный)."""
        with self.assertRaises(ValueError):
            generate_password(3, True, False, False)

    def test_length_too_large_raises(self):
        """ValueError при длине > 64 (негативный)."""
        with self.assertRaises(ValueError):
            generate_password(65, True, False, False)

    def test_boundary_min_length(self):
        """Граница: длина 4 допустима (граничный)."""
        pwd = generate_password(4, True, False, False)
        self.assertEqual(len(pwd), 4)

    def test_boundary_max_length(self):
        """Граница: длина 64 допустима (граничный)."""
        pwd = generate_password(64, False, True, False)
        self.assertEqual(len(pwd), 64)

    def test_zero_length_raises(self):
        """ValueError при длине 0 (граничный)."""
        with self.assertRaises(ValueError):
            generate_password(0, True, True, True)


class TestStorage(unittest.TestCase):
    """Тесты сохранения и загрузки истории."""

    def tearDown(self):
        if os.path.exists(_TEST_FILE):
            os.remove(_TEST_FILE)

    def test_save_and_load_roundtrip(self):
        """Сохранение и загрузка возвращают те же данные (позитивный)."""
        original = [{"password": "Test123!", "length": 8, "digits": True}]
        save_history(original)
        self.assertEqual(load_history(), original)

    def test_load_missing_file(self):
        """Загрузка без файла возвращает пустой список (позитивный)."""
        if os.path.exists(_TEST_FILE):
            os.remove(_TEST_FILE)
        self.assertEqual(load_history(), [])

    def test_load_corrupted_json(self):
        """Повреждённый JSON возвращает пустой список (негативный)."""
        with open(_TEST_FILE, "w", encoding="utf-8") as f:
            f.write("{{{not valid json")
        self.assertEqual(load_history(), [])

    def test_load_wrong_type(self):
        """Если файл содержит не список — возвращается пустой список (негативный)."""
        with open(_TEST_FILE, "w", encoding="utf-8") as f:
            json.dump({"key": "value"}, f)
        self.assertEqual(load_history(), [])

    def test_save_multiple_records(self):
        """Сохранение нескольких записей корректно (позитивный)."""
        records = [{"password": f"pass{i}", "length": i + 4} for i in range(5)]
        save_history(records)
        self.assertEqual(len(load_history()), 5)


if __name__ == "__main__":
    unittest.main(verbosity=2)
