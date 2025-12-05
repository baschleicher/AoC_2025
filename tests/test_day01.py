import src.solutions.day01 as day01


def test_day01_sample():
    sample = """1
2
3
"""
    assert day01.part1(sample) == 6
    assert day01.part2(sample) == 14
