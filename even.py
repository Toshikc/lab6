"""Проверка чисел на чётность."""


def is_even(n):
    """Возвращает True, если целое число чётное.

    Args:
        n (int): Проверяемое число.

    Returns:
        bool: True для чётного числа, False для нечётного.

    Raises:
        TypeError: Если передано не целое число (bool тоже не принимается).

    Example:
        >>> is_even(4)
        True
    """
    if isinstance(n, bool) or not isinstance(n, int):
        raise TypeError("n должно быть целым числом")
    return n % 2 == 0
