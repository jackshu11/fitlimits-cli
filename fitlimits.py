"""Worst-case diametral clearance for a hole and shaft, in mm."""
import argparse
import json
import re
from decimal import Decimal


def mm(text):
    if not re.fullmatch(r"[+-]?(?:[0-9]{1,9}(?:\.[0-9]{1,6})?|\.[0-9]{1,6})", text):
        raise ValueError("Use decimal mm (up to 9 integer and 6 fractional digits)")
    return Decimal(text)


def calculate(nominal, hole_low, hole_high, shaft_low, shaft_high):
    base, hl, hu, sl, su = map(mm, (nominal, hole_low, hole_high, shaft_low, shaft_high))
    if hl > hu or sl > su:
        raise ValueError("Lower deviation must not exceed upper deviation")
    if min(base, base + hl, base + sl) <= 0:
        raise ValueError("All diameters must be positive")
    low, high = hl - su, hu - sl
    if low == high == 0:
        fit = "line-to-line"
    elif low >= 0:
        fit = "clearance"
    elif high <= 0:
        fit = "interference"
    else:
        fit = "transition"

    def limits(a, b):
        return [format(x or 0, "f") for x in (a, b)]

    return dict(hole_mm=limits(base + hl, base + hu),
                shaft_mm=limits(base + sl, base + su),
                clearance_mm=limits(low, high), fit=fit)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("nominal", help="Common nominal diameter")
    for name in ("hole", "shaft"):
        parser.add_argument("--" + name, required=True, nargs=2,
                            metavar=("LOW", "HIGH"), help="Signed deviations in mm")
    parser.add_argument("--json", action="store_true", help="Emit JSON with decimal strings")
    args = parser.parse_args()
    try:
        result = calculate(args.nominal, *args.hole, *args.shaft)
    except ValueError as error:
        parser.error(str(error))
    if args.json:
        print(json.dumps(result))
    else:
        for key in ("hole_mm", "shaft_mm", "clearance_mm"):
            print(f"{key:14} {' .. '.join(result[key])}")
        print("fit           ", result["fit"])


if __name__ == "__main__":
    main()
