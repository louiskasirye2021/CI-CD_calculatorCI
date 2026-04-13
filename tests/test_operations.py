"""Unit tests for calculator operations."""

import pytest
from calculator.operations import add, subtract, multiply, divide, power, modulus


class TestAdd:
    def test_add_positive_numbers(self):
        assert add(2, 3) == 5

    def test_add_negative_numbers(self):
        assert add(-2, -3) == -5

    def test_add_mixed_sign(self):
        assert add(-2, 3) == 1

    def test_add_floats(self):
        assert add(1.5, 2.5) == 4.0

    def test_add_zero(self):
        assert add(0, 5) == 5


class TestSubtract:
    def test_subtract_positive_numbers(self):
        assert subtract(10, 4) == 6

    def test_subtract_negative_numbers(self):
        assert subtract(-5, -3) == -2

    def test_subtract_to_negative(self):
        assert subtract(3, 7) == -4

    def test_subtract_zero(self):
        assert subtract(5, 0) == 5


class TestMultiply:
    def test_multiply_positive_numbers(self):
        assert multiply(3, 4) == 12

    def test_multiply_by_zero(self):
        assert multiply(5, 0) == 0

    def test_multiply_negative_numbers(self):
        assert multiply(-3, -4) == 12

    def test_multiply_mixed_sign(self):
        assert multiply(-3, 4) == -12

    def test_multiply_floats(self):
        assert multiply(2.5, 4) == 10.0


class TestDivide:
    def test_divide_positive_numbers(self):
        assert divide(10, 2) == 5.0

    def test_divide_returns_float(self):
        assert divide(7, 2) == 3.5

    def test_divide_negative_numbers(self):
        assert divide(-10, -2) == 5.0

    def test_divide_mixed_sign(self):
        assert divide(-10, 2) == -5.0

    def test_divide_by_zero_raises(self):
        with pytest.raises(ValueError, match="Cannot divide by zero"):
            divide(10, 0)


class TestPower:
    def test_power_positive_exponent(self):
        assert power(2, 3) == 8

    def test_power_zero_exponent(self):
        assert power(5, 0) == 1

    def test_power_negative_exponent(self):
        assert power(2, -1) == 0.5

    def test_power_float_base(self):
        assert power(4, 0.5) == 2.0


class TestModulus:
    def test_modulus_basic(self):
        assert modulus(10, 3) == 1

    def test_modulus_even_division(self):
        assert modulus(10, 2) == 0

    def test_modulus_by_zero_raises(self):
        with pytest.raises(ValueError, match="Cannot perform modulus with zero"):
            modulus(10, 0)

    def test_modulus_negative_dividend(self):
        assert modulus(-10, 3) == 2
