"""Example grids for Advent of Code 2026, Day 3 (Foggy Forest).

Each grid is a list of strings (rows) made of '#' (tree) and '.' (ground).
EXAMPLES is a list of (grid, expected_square_count) pairs.
"""

ONE_SQUARE = [
    [
        "#...#",
        ".....",
        ".....",
        ".....",
        "#...#",
    ],
    [
        ".#..#",
        ".....",
        ".....",
        ".#..#",
        ".....",
    ],
    [
        ".....",
        ".....",
        ".##..",
        ".##..",
        ".....",
    ],
    [
        "#.###",
        ".##.#",
        "##.##",
        ".#.#.",
        ".##.#",
    ],
]

TWO_SQUARES = [
    [
        "#..#",
        ".##.",
        ".##.",
        "#..#",
    ],
    [
        "#...#",
        ".....",
        "..#.#",
        ".....",
        "#.#.#",
    ],
    [
        "#...#..",
        ".......",
        "..#...#",
        ".......",
        "#...#..",
        ".......",
        "..#...#",
    ],
    [
        ".##..",
        ".##.#",
        ".....",
        "#.##.",
        "..##.",
    ],
]

FIVE_SQUARES = [
    "#.#.#",
    ".....",
    "#.#.#",
    ".....",
    "#.#.#",
]

THIRTY_SQUARES = [
    "#####",
    "#####",
    "#####",
    "#####",
    "#####",
]

EXAMPLES = (
    [(g, 1) for g in ONE_SQUARE]
    + [(g, 2) for g in TWO_SQUARES]
    + [(FIVE_SQUARES, 5), (THIRTY_SQUARES, 30)]
)


def _validate():
    for grid, _ in EXAMPLES:
        assert len({len(row) for row in grid}) == 1, "non-rectangular grid"
        assert all(set(row) <= {"#", "."} for row in grid), "bad character"


_validate()
