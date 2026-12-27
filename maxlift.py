#!/usr/bin/env python3
"""maxlift: estimated one repetition maximum for a lift."""
import sys


def calc(weight_kg, reps):
    """maxlift takes weight_kg, reps."""
    return round(weight_kg*(1+reps/30), 1)


if __name__ == "__main__":
    if len(sys.argv) != 3:
        sys.exit("usage: maxlift.py weight_kg reps")
    maxlift_in = [float(x) for x in sys.argv[1:]]
    print(calc(*maxlift_in), "kg estimated max")
