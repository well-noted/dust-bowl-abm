"""Print the comparison runs' means (calibration/results.csv) as the table in the README.

    python tools/summarize.py

Soil is in kilograms for each square meter of the whole window, over the decade.
"""
import collections
import csv
import pathlib

here = pathlib.Path(__file__).resolve().parents[1]
AREA = 48 * 48 * 402.336**2

WHAT = {
    "base": "The model as built: 2017 wind, storm wind twice the mean, 30% into the air, soil drying as printed",
    "storm-1.5": "Storm wind 1.5 times the month's mean",
    "storm-2.5": "Storm wind 2.5 times the month's mean",
    "drying-fast": "Soil dries ten times faster after rain (coefficient 0.0162)",
    "1935": "Dodge City's wind of 1935 in place of 2017",
    "dust-10": "10% of what is lifted goes into the air",
    "1920s": "The 1920s (control decade: no drought)",
    "conservation": "Soil conservation (listing) and shelterbelts on, historical years",
}


def main():
    with (here / "calibration" / "results.csv").open(newline="", encoding="utf-8") as f:
        rows = list(csv.DictReader(f))
    by = collections.OrderedDict()
    for row in rows:
        by.setdefault(row["variant"], []).append(row)
    print(
        "| Variant | Families that left | Dust storm days | Soil taken, kg/m² | Into the air | Laid down again "
        "| Out along the ground | Topsoil left on plowed land | Patches worn below half |"
    )
    print("|---|---|---|---|---|---|---|---|---|")
    for variant, runs in by.items():
        mean = lambda key: sum(float(run[key]) for run in runs) / len(runs)
        left = [int(float(run["departures"])) for run in runs]
        print(
            f"| {WHAT.get(variant, variant)} | {100 * mean('departures') / mean('start_homesteads'):.0f}% "
            f"({min(left)} to {max(left)} of {mean('start_homesteads'):.0f}) | {mean('storm_days'):.0f} "
            f"| {mean('eroded_kg') / AREA:.1f} | {mean('suspended_kg') / AREA:.1f} | {mean('deposited_kg') / AREA:.1f} "
            f"| {mean('left_kg') / AREA:.1f} | {100 * mean('mean_topsoil_plowed'):.1f}% | {mean('worn_out_patches'):.0f} |"
        )
    worst = max(abs(float(row["balance_kg"])) / float(row["eroded_kg"]) for row in rows)
    print(f"\nThe wind's account is off by at most {worst:.1e} of what was taken, in any run.")


if __name__ == "__main__":
    main()
