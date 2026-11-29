"""Turns the output of one NetLogo run (app_open_offdesk.py / AppOpen) into the run record in data/.

The run (NetLogo 7.0.4, the model Dust-Bowl-real-place-native.nlogox, every setting at its default
except as named) is made with these AppOpen arguments, which `python tools/record_netlogo_run.py args`
prints as JSON (add 'set soil-conservation? true' and 'set shelterbelts? true' before
'random-seed 1935' for the conservation run):

    python offdesk/app_open_offdesk.py --checkout <checkout> --model examples/dustbowl-real-place/Dust-Bowl-real-place-native.nlogox -- <args>

Then `python tools/record_netlogo_run.py parse NETLOGO-OUTPUT.txt OUT-FOLDER` writes steps.json (the
format of data/conservation-run/steps.json, plus the families that left and the dust days this year)
and months.csv.
"""
import csv, json, pathlib, re, sys

MONTHS = ["January", "February", "March", "April", "May", "June", "July", "August", "September", "October", "November", "December"]
REPORT = '?(word ticks "|" month "|" year "|" count homesteads "|" departures "|" storms-this-year "|" dust-days-this-month)'


def args(extra=()):
    a = ["?wind-record", "?soil-drying-formula", "?end-with-period?", "?soil-conservation?", "?shelterbelts?",
         "set show-wind? false", "?show-wind?", *extra, "random-seed 1935", "setup", REPORT]
    for _ in range(120):
        a += ["go", REPORT]
    return a


def parse(text):
    rows = [tuple(int(v) for v in x.split("|")) for x in re.findall(r"=> (\d+\|\d+\|\d+\|\d+\|\d+\|\d+\|\d+)$", text, re.M)]
    assert len(rows) == 121, len(rows)
    return rows


if __name__ == "__main__":
    if sys.argv[1] == "args":
        print(json.dumps(args()))
    else:
        rows = parse(open(sys.argv[2], encoding="utf-8").read())
        out = pathlib.Path(sys.argv[3]); out.mkdir(parents=True, exist_ok=True)
        steps = [{"counts": [{"part": float(r[3]), "whole": float(rows[0][3])}],
                  "shows": {"dust-days-this-month": str(r[6]), "families-left": str(r[4]), "dust-days-this-year": str(r[5]),
                            "month-name": MONTHS[r[1] - 1], "year": str(r[2])}, "tick": float(r[0])} for r in rows]
        json.dump(steps, open(out / "steps.json", "w"), indent=1)
        with open(out / "months.csv", "w", newline="") as f:
            w = csv.writer(f); w.writerow(["tick", "month", "year", "families_farming", "families_left", "storm_days_this_year", "storm_days_this_month"])
            w.writerows(rows)
