"""
Test suite for the Calculator class.
"""

import pytest
from calculator.calculator import Calculator, InvalidInputException


class TestAddition:
    """Tests for the add method."""

    def test_add_positive_numbers(self):
        # Arrange
        calc = Calculator()
        a = 5
        b = 3
        expected = 8

        # Act
        result = calc.add(a, b)

        # Assert
        assert result == expected

    def test_add_negative_numbers(self):
        # Arrange
        calc = Calculator()
        a = -5
        b = -3
        expected = -8

        # Act
        result = calc.add(a, b)

        # Assert
        assert result == expected

    def test_add_positive_and_negative(self):
        # Arrange
        calc = Calculator()
        a = 5
        b = -3
        expected = 2

        # Act
        result = calc.add(a, b)

        # Assert
        assert result == expected

    def test_add_negative_and_positive(self):
        # Arrange
        calc = Calculator()
        a = -5
        b = 3
        expected = -2

        # Act
        result = calc.add(a, b)

        # Assert
        assert result == expected

    def test_add_positive_with_zero(self):
        # Arrange
        calc = Calculator()
        a = 5
        b = 0
        expected = 5

        # Act
        result = calc.add(a, b)

        # Assert
        assert result == expected

    def test_add_zero_with_positive(self):
        # Arrange
        calc = Calculator()
        a = 0
        b = 5
        expected = 5

        # Act
        result = calc.add(a, b)

        # Assert
        assert result == expected

    def test_add_floats(self):
        # Arrange
        calc = Calculator()
        a = 2.5
        b = 3.7
        expected = 6.2

        # Act
        result = calc.add(a, b)

        # Assert
        assert result == pytest.approx(expected)


class TestSubtraction:
    """Tests for the subtract method."""

    def test_subtract_positive_numbers(self):
        # Arrange
        calc = Calculator()
        a = 10
        b = 3
        expected = 7

        # Act
        result = calc.subtract(a, b)

        # Assert
        assert result == expected

    def test_subtract_negative_numbers(self):
        # Arrange
        calc = Calculator()
        a = -5
        b = -3
        expected = -2

        # Act
        result = calc.subtract(a, b)

        # Assert
        assert result == expected

    def test_subtract_positive_and_negative(self):
        # Arrange
        calc = Calculator()
        a = 5
        b = -3
        expected = 8

        # Act
        result = calc.subtract(a, b)

        # Assert
        assert result == expected

    def test_subtract_zero(self):
        # Arrange
        calc = Calculator()
        a = 5
        b = 0
        expected = 5

        # Act
        result = calc.subtract(a, b)

        # Assert
        assert result == expected

    def test_subtract_floats(self):
        # Arrange
        calc = Calculator()
        a = 5.5
        b = 2.2
        expected = 3.3

        # Act
        result = calc.subtract(a, b)

        # Assert
        assert result == pytest.approx(expected)


class TestMultiplication:
    """Tests for the multiply method."""

    def test_multiply_positive_numbers(self):
        # Arrange
        calc = Calculator()
        a = 4
        b = 5
        expected = 20

        # Act
        result = calc.multiply(a, b)

        # Assert
        assert result == expected

    def test_multiply_negative_numbers(self):
        # Arrange
        calc = Calculator()
        a = -4
        b = -5
        expected = 20

        # Act
        result = calc.multiply(a, b)

        # Assert
        assert result == expected

    def test_multiply_positive_and_negative(self):
        # Arrange
        calc = Calculator()
        a = 4
        b = -5
        expected = -20

        # Act
        result = calc.multiply(a, b)

        # Assert
        assert result == expected

    def test_multiply_with_zero(self):
        # Arrange
        calc = Calculator()
        a = 5
        b = 0
        expected = 0

        # Act
        result = calc.multiply(a, b)

        # Assert
        assert result == expected

    def test_multiply_floats(self):
        # Arrange
        calc = Calculator()
        a = 2.5
        b = 4.0
        expected = 10.0

        # Act
        result = calc.multiply(a, b)

        # Assert
        assert result == pytest.approx(expected)


class TestDivision:
    """Tests for the divide method."""

    def test_divide_positive_numbers(self):
        # Arrange
        calc = Calculator()
        a = 10
        b = 2
        expected = 5.0

        # Act
        result = calc.divide(a, b)

        # Assert
        assert result == expected

    def test_divide_negative_numbers(self):
        # Arrange
        calc = Calculator()
        a = -10
        b = -2
        expected = 5.0

        # Act
        result = calc.divide(a, b)

        # Assert
        assert result == expected

    def test_divide_positive_and_negative(self):
        # Arrange
        calc = Calculator()
        a = 10
        b = -2
        expected = -5.0

        # Act
        result = calc.divide(a, b)

        # Assert
        assert result == expected

    def test_divide_zero_numerator(self):
        # Arrange
        calc = Calculator()
        a = 0
        b = 5
        expected = 0.0

        # Act
        result = calc.divide(a, b)

        # Assert
        assert result == expected

    def test_divide_floats(self):
        # Arrange
        calc = Calculator()
        a = 7.5
        b = 2.5
        expected = 3.0

        # Act
        result = calc.divide(a, b)

        # Assert
        assert result == pytest.approx(expected)

    def test_divide_by_zero_raises_value_error(self):
        with pytest.raises(ValueError, match=r"^Cannot divide by zero$"):
            Calculator().divide(10, 0)


class TestInputValidation:
    @pytest.mark.parametrize(
        "method_name,a,b,expected",
        [
            ("add", 1000000, 0, 1000000),
            ("add", -1000000, 0, -1000000),
            ("add", 0, 1000000, 1000000),
            ("add", 0, -1000000, -1000000),
            ("subtract", 1000000, 0, 1000000),
            ("subtract", -1000000, 0, -1000000),
            ("multiply", 1000000, 1, 1000000),
            ("multiply", -1000000, 1, -1000000),
            ("divide", 1000000, 1, 1000000.0),
            ("divide", -1000000, 1, -1000000.0),
        ],
    )
    def test_valid_boundary_values(self, method_name, a, b, expected):
        method = getattr(Calculator(), method_name)
        assert method(a, b) == expected

    @pytest.mark.parametrize(
        "method_name,a,b",
        [
            ("add", 1000001, 0),
            ("add", -1000001, 0),
            ("add", 0, 1000001),
            ("add", 0, -1000001),
            ("subtract", 1000001, 0),
            ("subtract", -1000001, 0),
            ("subtract", 0, 1000001),
            ("subtract", 0, -1000001),
            ("multiply", 1000001, 1),
            ("multiply", -1000001, 1),
            ("multiply", 1, 1000001),
            ("multiply", 1, -1000001),
            ("divide", 1000001, 1),
            ("divide", -1000001, 1),
            ("divide", 1, 1000001),
            ("divide", 1, -1000001),
        ],
    )
    def test_out_of_range_raises_invalid_input_exception(self, method_name, a, b):
        method = getattr(Calculator(), method_name)
        with pytest.raises(
            InvalidInputException,
            match=r"^Input -?\d+ is outside valid range \[-1000000, 1000000\]$",
        ):
            method(a, b)
