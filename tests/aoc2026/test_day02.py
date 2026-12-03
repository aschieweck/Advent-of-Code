import pytest

from aoc2026.day02 import run_program, run_reshuffled_program


@pytest.mark.parametrize(
    "program,expected",
    [
        ("obbvb", 16),
        ("roygbv", 11),
        ("vbgyor", 30),
        ("vvvvvv", 35),
    ],
)
def test_run_program(program, expected):
    assert run_program(program) == expected


@pytest.mark.parametrize(
    "program,expected",
    [
        ("rybryb", 32),
        ("vrvbvg", 33),
        ("groovyyoyo", 55),
        ("roygbvroygbvroygbv", 103),
    ],
)
def test_run_reshuffled_program(program, expected):
    assert run_reshuffled_program(program) == expected
