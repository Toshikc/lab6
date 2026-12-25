"""Модульные тесты функции is_even (стиль AAA)."""
import pytest

from even import is_even


def test_positive_even():
    """Положительное чётное число."""
    number = 4                  # Arrange
    result = is_even(number)    # Act
    assert result is True       # Assert


def test_positive_odd():
    """Положительное нечётное число."""
    assert is_even(7) is False


def test_zero():
    """Граничный случай: ноль."""
    assert is_even(0) is True


@pytest.mark.parametrize("number, expected", [(-2, True), (-3, False)])
def test_negative(number, expected):
    """Отрицательные числа."""
    assert is_even(number) is expected


@pytest.mark.parametrize("bad_value", ["2", 2.0, None, True])
def test_invalid_input(bad_value):
    """Ошибочные входные данные вызывают TypeError."""
    with pytest.raises(TypeError):
        is_even(bad_value)
