"""Run the sister model's comparison runs (design note, stage D5) headless in NetLogo 7.0.4 and
write calibration/results.csv: the 1930s decade under each variant below, three runs each with
the same three random seeds (11, 12, 13), so that the variants differ by their setting and not
by their draws.

    python tools/calibrate.py            every variant (about a minute and a half each)
    python tools/calibrate.py base 1935  only the variants named

A variant changes widgets only, so each is a BehaviorSpace experiment written to a setup file.
"""
import csv
import pathlib
import sys
from xml.sax.saxutils import quoteattr

import nlrun

here = pathlib.Path(__file__).resolve().parents[1]
out = here / "calibration"

METRICS = [
    ("homesteads", "count homesteads"),
    ("departures", "departures"),
    ("storm_days", "storms-total"),
    ("soil_out_patches", "soil-out"),
    ("eroded_kg", "item 1 wind-account"),
    ("suspended_kg", "item 2 wind-account"),
    ("deposited_kg", "item 3 wind-account"),
    ("left_kg", "item 4 wind-account"),
    ("capped_kg", "item 5 wind-account"),
    ("balance_kg", "wind-balance"),
    ("mean_topsoil", "mean [ topsoil ] of patches"),
    ("mean_topsoil_plowed", "mean [ topsoil ] of patches with [ land-use != \"grass\" ]"),
    ("worn_out_patches", "count patches with [ topsoil < 0.5 ]"),
    ("built_up_patches", "count patches with [ topsoil > 1.05 ]"),
    ("fields", "count patches with [ land-use = \"field\" ]"),
    ("abandoned", "count patches with [ land-use = \"abandoned\" ]"),
    ("start_homesteads", "initial-number-homesteads"),
]


def q(text):
    return '"' + text + '"'


# calibration/results.csv was made with the defaults before 2026-11-15 (Dodge City's wind of 2017, soil drying as printed), so each
# variant names them, and a variant that changes one of the two gives its own value instead.
OLD = {"wind-record": q("Dodge City 2017"), "soil-drying-formula": q("as printed (0.00162)")}


def _old(*changes):
    settings = dict(OLD)
    settings.update(changes)
    return list(settings.items())


VARIANTS = {
    "base": _old(),
    "storm-1.5": _old(("storm-wind-factor", "1.5")),
    "storm-2.5": _old(("storm-wind-factor", "2.5")),
    "drying-fast": _old(("soil-drying-formula", q("ten times faster (0.0162)"))),
    "1935": _old(("wind-record", q("Dodge City 1935"))),
    "dust-10": _old(("dust-share", "10")),
    "1920s": _old(("data-period", q("1920-29 (control)"))),
    "conservation": _old(("soil-conservation?", "true"), ("shelterbelts?", "true")),
}


def experiment(name, constants):
    always = [("show-wind?", "false"), ("end-with-period?", "true")]
    sets = "\n".join(
        f'      <enumeratedValueSet variable="{var}"><value value={quoteattr(value)}></value></enumeratedValueSet>'
        for var, value in always + constants
    )
    metrics = "\n".join(f"      <metric>{expr.replace('<', '&lt;').replace('>', '&gt;')}</metric>" for _, expr in METRICS)
    return (
        '<?xml version="1.0" encoding="utf-8"?>\n<experiments>\n'
        f'  <experiment name="{name}" repetitions="3" sequentialRunOrder="true" runMetricsEveryStep="false" timeLimit="120">\n'
        "    <setup>random-seed 10 + behaviorspace-run-number setup</setup>\n    <go>go</go>\n"
        f"    <metrics>\n{metrics}\n    </metrics>\n    <constants>\n{sets}\n    </constants>\n"
        "  </experiment>\n</experiments>\n"
    )


def main():
    out.mkdir(exist_ok=True)
    names = sys.argv[1:] or list(VARIANTS)
    results = out / "results.csv"
    rows = []
    if results.exists():
        with results.open(newline="", encoding="utf-8") as f:
            rows = [row for row in csv.DictReader(f) if row["variant"] not in names]
    for name in names:
        setup = out / f"{name}.xml"
        table = out / f"{name}.table.csv"
        setup.write_text(experiment(name, VARIANTS[name]), encoding="utf-8", newline="\n")
        done = nlrun.run(str(here / "Dust-Bowl-real-place.nlogox"), name, str(table), str(setup))
        if done.returncode != 0 or not table.exists():
            sys.exit(f"{name}: NetLogo failed\n{done.stderr[-2000:]}")
        with table.open(newline="", encoding="utf-8") as f:
            lines = list(csv.reader(f))
        head = next(i for i, line in enumerate(lines) if line and line[0] == "[run number]")
        columns = lines[head]
        first = columns.index("[step]") + 1
        for line in lines[head + 1 :]:
            row = {"variant": name, "seed": str(10 + int(line[0]))}
            for (label, _), value in zip(METRICS, line[first:]):
                row[label] = value
            rows.append(row)
        setup.unlink()
        table.unlink()
        print(name, "done", flush=True)
    order = {name: i for i, name in enumerate(VARIANTS)}
    rows.sort(key=lambda row: (order.get(row["variant"], 99), int(row["seed"])))
    with results.open("w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, ["variant", "seed"] + [label for label, _ in METRICS], lineterminator="\n")
        writer.writeheader()
        writer.writerows(rows)
    print("wrote", results)


if __name__ == "__main__":
    main()
