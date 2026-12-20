import pytest

from app.discount import final_price


def test_regular_order():
    assert final_price(1000) == 1000


def test_just_below_threshold():
    assert final_price(4999) == 4999


def test_discount_starts_at_threshold():
    assert final_price(5000) == 4750


def test_zero_amount():
    with pytest.raises(ValueError):
        final_price(0)


def test_negative_amount():
    with pytest.raises(ValueError):
        final_price(-1)


def test_rounds_down():
    assert final_price(5001) == 4750
