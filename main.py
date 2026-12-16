"""One-line entry for make.fun: funniest excuse for hitting snooze."""
import os

LINE = "My alarm and I are in couples therapy, and snooze—the mediator—keeps prescribing nine more minutes."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)
    os.chmod("/output/entry.txt", 0o644)


if __name__ == "__main__":
    main()
