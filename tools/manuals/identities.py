"""Test physical relations between the five result columns in all 150 tables.

The first two CSV (comma-separated value) fields are the example and row
numbers. The remaining fields are named in the order printed by that example.
Each equation below returns a residual, the left side minus the right side.
An exact calculation would give zero. We allow for floating-point rounding.
Run from the project root with python tools/manuals/identities.py.
"""
import csv
from math import atan, cos, exp, expm1, isfinite, log, pi
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
LANGUAGES = ("python", "rust", "c", "wolfram", "maple", "matlab")
# Each entry is the number of rows in one language, starting with example 1.
LENGTHS = (65, 31, 16, 32, 16, 17, 17, 27, 33, 32, 41, 33, 25, 49,
           33, 33, 33, 33, 41, 25, 33, 33, 31, 17, 17)


def residuals(number, values):
    """Cross-check reported quantities without treating one language as truth."""
    if number == 1:
        _, size, slope, _, residual = values
        return [slope**2 + size**2 - 6*size - 16 - residual]
    if number == 2:
        angle, launch, arrival, redshift, delay = values
        return [launch + arrival - 6, launch*(1 + redshift) - arrival,
                delay - 3*pi - 10*cos(angle)]
    if number == 3:
        level, sign, eigenvalue, multiplicity, energy = values
        return [sign**2 - 1, multiplicity - (level + 1)*(level + 2),
                energy**2 - eigenvalue**2 - 4]
    if number == 4:
        _, real, imaginary, transmitted, probability = values
        # Probability conservation uses both parts of the first amplitude.
        return [real**2 + imaginary**2 + probability - 1, transmitted**2 - probability]
    if number == 5:
        corners, orientation, kinetic, mass, squared = values
        return [orientation - (-1)**int(corners), mass - 2*corners,
                squared - kinetic - mass**2]
    if number == 6:
        fraction, _, mass, radius, radial_scale = values
        return [2*mass - fraction*radius, radial_scale - 2*(1 + 6*fraction)]
    if number == 7:
        _, angular, radial, density, weyl_square = values
        # The trace measures the density. The difference measures anisotropy.
        return [radial + 2*angular + density, weyl_square - (16/3)*(radial-angular)**2]
    if number == 8:
        _, _, radius, outgoing, ingoing = values
        return [radius*(outgoing-ingoing) - 4/5]
    if number == 9:
        _, _, slope, radial_scale, difference = values
        return [difference - radial_scale**2 + slope**2]
    if number == 10:
        _, factor, length, _, defect = values
        return [length*defect - 2*factor]
    if number == 11:
        interval, visibility, click, purity, minimum = values
        # The analyzer makes one turn per clock unit. Only its aligned
        # reading is the larger eigenvalue of the state.
        return [2*purity - 1 - visibility**2,
                2*click - 1 - visibility*cos(2*pi*interval), 2*minimum - 1 + visibility]
    if number == 12:
        _, matching, opposite, independent, negativity = values
        return [matching - independent**2, matching - 2*negativity, opposite - 1]
    if number == 13:
        _, control, energy, rate, deficit = values
        return [rate + 2*(energy-control), energy + deficit - 2.25]
    if number == 14:
        momentum, warm, cool, radiation, coherence = values
        # Normalize the spectrum to integrated radiation density 0.64.
        # Each thermal integral contributes 7*pi^4/120 times the fourth
        # power of its temperature relative to the warmer population.
        normalization = 0.64*120/(7*pi**4*(1 + 1/16))
        return [radiation - normalization*momentum**3*(warm+cool), 4*coherence - warm + cool]
    if number == 15:
        size, rate, derivative, classical, _ = values
        # Differentiate the implicit equation for the dimensionless rate
        # with respect to dimensionless time. The classical rate lacks this correction.
        coefficient = 11/(48000*pi**2)
        return [rate**2 - coefficient*rate**4 - classical**2,
                derivative*(1 - 2*coefficient*rate**2) + 3*0.36/size**6 + 2*0.64/size**4]
    if number == 16:
        _, interval, _, central, _ = values
        return [central - exp(-2*interval)]
    if number == 17:
        _, occupation, interaction, overlap, _ = values
        return [occupation + interaction, overlap - exp(-occupation)]
    if number == 18:
        _, strength, chance, conditional, _ = values
        # The source has mean sign 0.6 before the measurement. The conditional
        # sign is the updated mean, given the positive detector reading.
        return [2*chance - 1 - 0.6*strength, 2*chance*conditional - 0.6 - strength]
    if number == 19:
        time, exponent, visibility, slope, _ = values
        return [visibility - exp(-exponent), slope - 4*log(2)*((1-1j*time)**-5).imag]
    if number == 20:
        _, ground, _, field, interaction = values
        return [1.2*ground - field - interaction]
    if number == 21:
        _, correlation, matching, opposite, minimum = values
        return [matching*opposite - 1/16, minimum - 1 + abs(correlation)]
    if number == 22:
        cutoff, _, remainder, sudden, _ = values
        return [remainder + atan(cutoff), sudden - cutoff**4/(4*pi)]
    if number == 23:
        width, amplitude, displacement, error, _ = values
        # expm1 evaluates exp(x) - 1 accurately for a tiny displacement.
        return [2*error + expm1(-4*displacement),
                displacement - pi*(amplitude*width)**2/(1 + width**2)**3]
    if number == 24:
        phase, offset, radius, speed, scale = values
        # Eliminate the phase using the energy integral at the half-fraction layer.
        return [2**0.5*radius - 1 - cos(phase),
                radius*(speed**2 + 0.5) - 2**-0.5,
                scale - 2**0.5*(radius - offset*speed)]
    if number == 25:
        profile, trial, remaining, radius, tide = values
        # At a marginal sphere the radius must equal twice the enclosed mass.
        rise = profile*24/25
        return [trial + remaining - pi, radius - 2*(1+rise)*(24/25)**1.5,
                tide*(1+3*rise) - rise + 1]
    raise ValueError(f"No equation for example {number}")


def main():
    largest = 0.0
    total = 0
    failures = []
    for number, size in enumerate(LENGTHS, 1):
        folder, = (ROOT / "examples").glob(f"{number:02d}-*")
        for language in LANGUAGES:
            path = folder / "results" / (language + ".csv")
            with path.open(encoding="utf-8-sig", newline="") as stream:
                rows = list(csv.reader(stream))
            if len(rows) != size:
                raise ValueError(f"{path} expected {size} rows, got {len(rows)}")
            for index, row in enumerate(rows):
                example, position, *values = map(float, row)
                if (example, position) != (number, index) or len(values) != 5 or not all(map(isfinite, values)):
                    raise ValueError(f"{path} invalid record on line {index+1}")
                errors = list(map(abs, residuals(number, values)))
                if not all(map(isfinite, errors)) or max(errors) > 1e-10:
                    failures.append((number, language, index, errors))
                    break
                largest = max(largest, *errors)
                total += 1
    if failures:
        raise SystemExit("\n".join(map(str, failures)))
    print(f"PASS. Checked {total} rows. Largest absolute residual {largest:.3g}.")


if __name__ == "__main__":
    main()
