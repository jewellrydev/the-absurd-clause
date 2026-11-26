#!/usr/bin/env python3
"""Section 12.4 — entry for The Absurd Clause Contest on make.fun.

Prints exactly one sentence (at most 200 characters) phrased as a clause
buried deep inside a terms-of-service agreement.
"""

LINE = "Section 12.4: By continuing to breathe near this device, you agree to name your first notification 'Kevin' and thank it every morning."


def main() -> None:
    assert "\n" not in LINE
    assert len(LINE) <= 200
    print(LINE)


if __name__ == "__main__":
    main()
