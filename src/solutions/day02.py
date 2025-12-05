"""Example solution module for day01.

Each module should expose two functions:
  - part1(input: str) -> Any
  - part2(input: str) -> Any

Keep heavy computation inside these functions so tests can import the module safely.
"""

from typing import List
from numpy import cumsum


def input_lines(input: str) -> List[str]:
    s = input.strip()
    if not s:
        return []
    return [(line) for line in s.split(',') if line.strip()]


def part1(input: str):
    # """Return the sum of integer lines."""

    zero_count = 0
    location = 50

    lines = input_lines(input)

    for x in range(len(lines)):
        print(lines[x])
        
    #     if lines[x][:1] == 'L':
    #         location -= int(lines[x][1:])%100
    #         if location < 0:
    #             location += 100
    #     elif lines[x][:1] == 'R':
    #         location += int(lines[x][1:])%100
    #         if location >= 100:
    #             location -= 100

    #     # print(location)

    #     if location == 0:
    #         zero_count += 1

    # return (zero_count)


def part2(input: str):
    # zero_count = 0
    # location = 50
    # start_location = 50

    # lines = input_lines(input)

    # for x in range(len(lines)):
    #     print("Start Location:", start_location)

    #     if lines[x][:1] == 'L':
    #         location -= int(lines[x][1:])%100
            
    #         if location <= 0 and start_location != 0:
    #             zero_count += 1 + (int(lines[x][1:])//100)
    #             if location != 0:
    #                 location += 100
    #         elif location <= 0 and start_location == 0:
    #             zero_count += (int(lines[x][1:])//100)
    #             location += 100
    #     elif lines[x][:1] == 'R':
    #         location += int(lines[x][1:])%100
    #         if location >= 100 and start_location != 0:
    #             zero_count += 1 + (int(lines[x][1:])//100)
    #             location -= 100
    #         elif location >= 100 and start_location == 0:
    #             zero_count += (int(lines[x][1:])//100)
    #             location -= 100

    #     start_location = location

    #     print("Movement:", lines[x])
    #     print("End Location:", location)
    #     print("Count: ", zero_count)

    #     # if location == 0:
    #     #     zero_count += 1

    # inputs = input_lines(input)

    # # Parse to directions
    # parsed = [(1 if x[0] == 'R' else - 1) * int(x[1:]) for x in inputs]
    # parsed.insert(0, 50)

    # # Get sum
    # positions = cumsum(parsed)

    # # Answer
    # total = sum(positions % 100 == 0)

    # # Part 2
    # # Check the different hundred ranges to track clicks
    # # Because the ranges run X00-X99, we need to account for two special
    # # cases specifically when going left - if we go left and end on 0, we
    # # don't change range but should click so we so need to add one; if we
    # # go left starting from 0, we change range but shouldn't have a new
    # # click, so we take one away
    # passes = [abs(position // 100 - positions[i-1] // 100) +
    #         (1 if ((position < positions[i - 1]) & (position % 100 == 0)) else 0) -
    #         (1 if ((position < positions[i - 1]) & (positions[i - 1] % 100 == 0)) else 0)
    #         for i, position in enumerate(positions)][1:]

    # new_total = sum(passes)

        

    return #(new_total)
