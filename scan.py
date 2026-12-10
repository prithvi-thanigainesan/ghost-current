"""Simulate a transverse magnetic line scan above two long current paths."""
import argparse
import csv
from math import pi
from pathlib import Path

MU_0 = 4 * pi * 1e-7


def field(x_mm, wire_mm, height_mm, current_a):
    """Normal magnetic field in microtesla for a wire carrying current along +y."""
    dx = (x_mm - wire_mm) / 1000
    z = height_mm / 1000
    return -1e6 * MU_0 * current_a * dx / (2 * pi * (dx**2 + z**2))


def scan(height, diverted):
    for i in range(-120, 121):
        x = i / 10
        reference = field(x, -3, height, 1)
        sample = (1 - diverted) * reference + field(x, 3, height, diverted)
        yield x, reference, sample, sample - reference


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--height', type=float, default=2, help='sensor height in mm')
    parser.add_argument('--diverted', type=float, default=.25, help='fraction of 1 A diverted')
    parser.add_argument('--output', type=Path, default=Path('scan.csv'))
    args = parser.parse_args()
    if not 0 < args.height < float('inf') or not 0 <= args.diverted <= 1:
        parser.error('height must be positive and finite, diverted must be between 0 and 1')
    with args.output.open('w', newline='') as stream:
        writer = csv.writer(stream)
        writer.writerow(['x_mm', 'reference_uT', 'sample_uT', 'difference_uT'])
        writer.writerows(scan(args.height, args.diverted))


if __name__ == '__main__':
    main()
