"""Print the backup-reindeer line.

Brenda has waited since 1987 for one phone call from the North Pole.
The specificity is the joke: a mundane name, an exact year, a single
flight, and a harness ironed every Christmas Eve just in case.
"""

NAME = "Brenda"
ON_CALL_SINCE = 1987
FLIGHTS = "exactly once"
EVE_RITUAL = "irons her harness every Christmas Eve"
MAX_CHARS = 160


def build_line():
    return (
        f"Santa's backup reindeer is {NAME}: on call since "
        f"{ON_CALL_SINCE}, flown {FLIGHTS}, and she still "
        f"{EVE_RITUAL}."
    )


def main():
    line = build_line()
    if len(line) > MAX_CHARS:
        raise ValueError(f"line is {len(line)} characters, cap is {MAX_CHARS}")
    if NAME not in line or str(ON_CALL_SINCE) not in line:
        raise ValueError("the name and the year carry the joke; keep both")
    # Brenda would want the harness checked twice, so the line is too:
    # one breath, one name, no Rudolph cosplay.
    print(line)


if __name__ == "__main__":
    main()
