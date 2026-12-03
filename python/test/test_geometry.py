import pytest

from myutils.geometry import Point


@pytest.mark.parametrize(
    ("angle", "expected"),
    [
        (90, (1, 0)),
        (-270, (1, 0)),
        (180, (0, 1)),
        (-180, (0, 1)),
        (270, (1, 2)),
        (-90, (1, 2)),
    ],
)
def test_rotate_around_returns_new_point(angle, expected):
    point = Point(2, 1)

    rotated = point.rotate_around(Point(1, 1), angle)

    assert rotated == expected
    assert rotated is not point
    assert point == (2, 1)


def test_rotate_around_arbitrary_angle_returns_new_point():
    point = Point(3, 1)

    rotated = point.rotate_around((1, 1), 45)

    assert rotated.tuple == pytest.approx((1 + 2**0.5, 1 - 2**0.5))
    assert rotated is not point
    assert point == (3, 1)
