from benford.core import first_digit


def test_first_digit_simple_number():
    assert first_digit(123) == 1


def test_first_digit_negative_number():
    assert first_digit(-45) == 4
