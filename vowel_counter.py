def count_vowels(text):
    """
    Функция для подсчета количества гласных букв в строке.
    Учитываются как строчные, так и прописные гласные английского алфавита.
    """
    vowels = "aeiouAEIOU"
    count = 0
    for char in text:
        if char in vowels:
            count += 1
    return count


# Альтернативная реализация с использованием list comprehension
def count_vowels_v2(text):
    """
    Альтернативная реализация с использованием list comprehension.
    """
    vowels = "aeiouAEIOU"
    return sum(1 for char in text if char in vowels)