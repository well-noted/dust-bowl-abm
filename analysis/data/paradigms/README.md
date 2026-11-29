# The behavior-paradigm tournament: saved runs

The runs behind section 9 of the analysis notebook and the Info's section "Comparing paradigms".

- `per-run-summary.csv`: one row for each of the 210 runs (7 paradigms x 30 seeds): the paradigm, replicate, seed, the final month (120) and the 35 metrics at the end.
- `per-month.csv`: the same runs month by month (25,410 rows).
- Each file has a `.csv.dictionary.toml` with its columns, source, license and error.

## How they were made

- Model: `Dust-Bowl-real-place-native.nlogox`, the file the examples ship.
- Experiment: the shipped "Homesteads paradigm tournament": the 7 paradigms of `how-families-decide`, `random-seed (1000 + replicate)`, 120 months, 35 metrics every month, every other setting at its default. The shipped experiment has replicates 1 to 10; these runs use replicates 1 to 30 (seeds 1001 to 1030), made by changing only the replicate list of the experiment. The seeds are the same in every paradigm.
- Engine: the native engine (4 workers). On seeds 1001 to 1003, all 7 paradigms, 121 rows each: 96,558 values compared as text with NetLogo 7.0.4 headless run on the same experiment, 0 differ.
- Scratch copy: `logos run` needed a `[project]` table with a `model` line in `logos.toml`, which the shipped `logos.toml` does not have, so the run used a scratch copy of the folder with that table added. The shipped files are untouched.

```
logos run "Homesteads paradigm tournament" . --engine native --setup-file setup30.xml --workers 4 --out out/native30
```

run in the scratch copy of the model folder. The result is NetLogo's table format; the two files here are that table written tidy (one column each for paradigm, replicate, seed and month, then the metrics). The complete table (8.8 MB) is not shipped.

## What the numbers are

Final values are those at month 120. Because a family's choice draws random numbers, the paradigms do not draw the same ones, so the same seed gives slightly different weather in different paradigms (see section 9 of the notebook).
