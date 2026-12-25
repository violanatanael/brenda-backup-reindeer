LINE = (
    "Santa's backup reindeer is Brenda: on call since 1987, flown "
    "exactly once, and she still irons her harness every Christmas Eve."
)


def main() -> None:
    assert len(LINE) <= 160
    print(LINE)


if __name__ == "__main__":
    main()
