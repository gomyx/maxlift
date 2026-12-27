# maxlift

Clock page CLK2612270230A, published 2026-12-27 02:30 UTC.

A set of five tells a lifter a surprising amount without ever loading the frightening bar.

`maxlift` answers one question from the command line: the estimated one repetition maximum for a lift. Python 3 is the only requirement.

## Quick start

From the folder holding `maxlift.py`, type:

```sh
python3 maxlift.py 80 2
```

You should see this from `maxlift`:

```
85.3 kg estimated max
```

The order is weight_kg, reps; decimals are fine.

## Sample calls

What a terminal shows when `maxlift` is run over those inputs.

```console
$ python3 maxlift.py 20 2
21.3 kg estimated max
$ python3 maxlift.py 20 3
22.0 kg estimated max
$ python3 maxlift.py 20 5
23.3 kg estimated max
$ python3 maxlift.py 20 8
25.3 kg estimated max
$ python3 maxlift.py 20 10
26.7 kg estimated max
$ python3 maxlift.py 40 2
42.7 kg estimated max
$ python3 maxlift.py 40 3
44.0 kg estimated max
$ python3 maxlift.py 40 5
46.7 kg estimated max
$ python3 maxlift.py 40 8
50.7 kg estimated max
$ python3 maxlift.py 40 10
53.3 kg estimated max
$ python3 maxlift.py 60 2
64.0 kg estimated max
$ python3 maxlift.py 60 3
66.0 kg estimated max
$ python3 maxlift.py 60 5
70.0 kg estimated max
$ python3 maxlift.py 60 8
76.0 kg estimated max
$ python3 maxlift.py 60 10
80.0 kg estimated max
$ python3 maxlift.py 80 2
85.3 kg estimated max
$ python3 maxlift.py 80 3
88.0 kg estimated max
$ python3 maxlift.py 80 5
93.3 kg estimated max
$ python3 maxlift.py 80 8
101.3 kg estimated max
$ python3 maxlift.py 80 10
106.7 kg estimated max
$ python3 maxlift.py 100 2
106.7 kg estimated max
$ python3 maxlift.py 100 3
110.0 kg estimated max
$ python3 maxlift.py 100 5
116.7 kg estimated max
$ python3 maxlift.py 100 8
126.7 kg estimated max
$ python3 maxlift.py 100 10
133.3 kg estimated max
$ python3 maxlift.py 140 2
149.3 kg estimated max
$ python3 maxlift.py 140 3
154.0 kg estimated max
$ python3 maxlift.py 140 5
163.3 kg estimated max
$ python3 maxlift.py 140 8
177.3 kg estimated max
$ python3 maxlift.py 140 10
186.7 kg estimated max
```

## Source

The listing for `maxlift.py` in full:

```python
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
```
## Notes

The Epley estimate grows unreliable past about ten repetitions. Never test a true maximum without a spotter.

## As a module

Inside a program, `maxlift.calc` hands back a value without the label:

```python
>>> from maxlift import calc
>>> calc(80.0, 2.0)
85.3
```

## Worked values

For a quick lookup without running `maxlift`, scan the grid below.

| weight_kg | reps | maxlift says |
|---|---|---|
| 20 | 2 | 21.3 kg estimated max |
| 20 | 3 | 22.0 kg estimated max |
| 20 | 5 | 23.3 kg estimated max |
| 20 | 8 | 25.3 kg estimated max |
| 20 | 10 | 26.7 kg estimated max |
| 40 | 2 | 42.7 kg estimated max |
| 40 | 3 | 44.0 kg estimated max |
| 40 | 5 | 46.7 kg estimated max |
| 40 | 8 | 50.7 kg estimated max |
| 40 | 10 | 53.3 kg estimated max |
| 60 | 2 | 64.0 kg estimated max |
| 60 | 3 | 66.0 kg estimated max |
| 60 | 5 | 70.0 kg estimated max |
| 60 | 8 | 76.0 kg estimated max |
| 60 | 10 | 80.0 kg estimated max |
| 80 | 2 | 85.3 kg estimated max |
| 80 | 3 | 88.0 kg estimated max |
| 80 | 5 | 93.3 kg estimated max |
| 80 | 8 | 101.3 kg estimated max |
| 80 | 10 | 106.7 kg estimated max |
| 100 | 2 | 106.7 kg estimated max |
| 100 | 3 | 110.0 kg estimated max |
| 100 | 5 | 116.7 kg estimated max |
| 100 | 8 | 126.7 kg estimated max |
| 100 | 10 | 133.3 kg estimated max |
| 140 | 2 | 149.3 kg estimated max |
| 140 | 3 | 154.0 kg estimated max |
| 140 | 5 | 163.3 kg estimated max |
| 140 | 8 | 177.3 kg estimated max |
| 140 | 10 | 186.7 kg estimated max |

## Errors

There are no options or config files for `maxlift`. Give it the wrong number of values and it exits after showing usage. Values that cannot be parsed as floats stop it with a traceback.

