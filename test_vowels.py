import pytest
from vowel_counter import count_vowels

def test_only_vowels():
    """Тест для строки, содержащей только гласные."""
    # Только строчные гласные
    assert count_vowels("aeiou") == 5
    # Только прописные гласные
    assert count_vowels("AEIOU") == 5
    # Смешанный регистр гласных
    assert count_vowels("aEiOU") == 5
    # Длинная строка только с гласными
    assert count_vowels("aeiouaeiouaeiou") == 15

def test_no_vowels():
    """Тест для строки, не содержащей гласных."""
    # Только согласные
    assert count_vowels("bcdfg") == 0
    # Только цифры
    assert count_vowels("12345") == 0
    # Только специальные символы
    assert count_vowels("!@#$%") == 0
    # Пустая строка
    assert count_vowels("") == 0
    # Пробелы и согласные
    assert count_vowels("bc df gh") == 0

def test_mixed_strings():
    """Тест для смешанных строк с гласными и согласными."""
    # Строчные буквы
    assert count_vowels("hello world") == 3
    # Прописные буквы
    assert count_vowels("HELLO WORLD") == 3
    # Смешанный регистр
    assert count_vowels("Hello World") == 3
    # С числами и символами
    assert count_vowels("Python 3.9 is awesome!") == 7
    # Русский текст (должен вернуть 0, так как функция считает только английские гласные)
    assert count_vowels("Привет мир") == 0

def test_edge_cases():
    """Тест граничных случаев."""
    # Одна гласная
    assert count_vowels("a") == 1
    # Одна согласная
    assert count_vowels("b") == 0
    # Только пробелы
    assert count_vowels("   ") == 0
    # Строка с повторяющимися гласными
    assert count_vowels("aaaeeeiii") == 9

# Дополнительные тесты для проверки корректности работы с разными регистрами
def test_case_sensitivity():
    """Тест чувствительности к регистру."""
    assert count_vowels("AaEeIiOoUu") == 10
    assert count_vowels("aA") == 2
    assert count_vowels("Programming") == 3




