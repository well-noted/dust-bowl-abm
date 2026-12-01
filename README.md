# Dust Bowl on a real place: Morton County, Kansas

**Wheat farm families on the High Plains in the 1930s: drought, dust storms, debt, and the New Deal programs, on a real 12-mile square of Morton County, in the southwest corner of Kansas.**

Version v1.0.1 · GPL v3 or later · Thomas Tuoti

<table>
<tr>
<td align="center" valign="top"><img src="info/dust-storm-run.gif" width="384" alt="The Morton County window in NetLogo from October 1935 to April 1936: brown clouds of soil blow across the map in each month's dust storms."><br><b>Rendered by NetLogo 7.0.4</b></td>
<td align="center" valign="top"><img src="info/dust-storm-run-streaks.gif" width="384" alt="The same run: the wind's streaks show over the fields during the dust storms."><br><b>Rendered by Logos modeling software</b></td>
</tr>
</table>

<sup>*The same run twice, October 1935 to April 1936: `random-seed 1935`, every other setting at its default, `show-wind?` on. On the left, rendered by NetLogo 7.0.4 (57 frames; the month and its number of dust storm days are written under each frame; April 1936 has 15), where the dust is drawn as translucent brown clouds that blow across the view while a storm lasts. On the right (44 frames), the wind's streaks show over the fields. The two programs draw the view differently; what the model computes is the same. The NetLogo frames were drawn by a copy of the model with one extra line that saves each frame; nothing in the model's behavior is changed.*</sup>

## What it is

The 1930s on the Plains are remembered as the Dirty Thirties, the decade of the Dust Bowl. The model asks what the wind took from the plowed land of the High Plains in those years, where it went, and how that -- with drought, wheat prices, debt, and the New Deal programs -- drove families to hold on, plow more, conserve, or leave.

[![A windmill in blowing dust, a frame from the 1936 film Dust Storm. Click to open the video.](info/dust-storm-1936-windmill.png)](info/dust-storm-1936.mp4)

<sup>*The real thing, for comparison: [Dust Storm (1936)](info/dust-storm-1936.mp4), 2 minutes 22 seconds, 9.3 MB, in this folder's `info/`. It is an excerpt from The Plow That Broke the Plains, directed by Pare Lorentz; Internet Archive item [CEP526](https://archive.org/details/CEP526), public domain according to the archive's metadata. GitHub shows the link, not a player: click the picture to open the video. The Info tab in the Logos app plays it; NetLogo's shows a frame.*</sup>

The land, its soils, and the farms' numbers come from the records. The wind takes soil from the plowed fields and lays it down downwind, and families that can no longer carry their debt leave. One tick is a month; one patch is a quarter of a quarter section of the Public Land Survey: 40 acres, a quarter of a mile on a side. The Info tab says what is real, what is drawn, and what is assumed.

![One month, step by step: the model's go procedure drawn as a flowchart from its code.](info/dust-bowl-one-month-flowchart.png)

<sup>*One month, step by step: the model's go procedure drawn as a flowchart from its code. Settings: model defaults (the flowchart is the same for any seed).*</sup>

## What it found

The Info reports one run in detail (the section "What was found"):

- In one run (`random-seed 1935`, every setting at its default), nine families left: three in 1934, one in 1935, three in 1937, and two in 1938.

- With soil conservation and shelterbelts on, the same seed leaves 70 of the 79 families farming at month 120, as it does with them off.

- Across the seven behavior paradigms (30 matched seeds each, default settings), the mean number of families that left by month 120 runs from 2.9 (`prospect-theory`) to 16.2 (`satisficing`), with 11.5 for the default `random-utility`. The Info's section "Comparing paradigms" has the table and what it does not say.

![The map at the start and at the end of one run: 79 white houses at month 0; at month 120 the houses of the families that left are gone, their land dark gray and their house sites near black.](info/families-leave.png)

<sup>*Month 0 (left) and month 120 (right) of one run, in NetLogo's own view: random-seed 1935, every other setting at its default. Rendered by NetLogo 7.0.4.*</sup>

![Two maps of the window at month 120 side by side: this run with the model's default settings, and a run with soil conservation and shelterbelts on.](info/without-and-with-conservation.png)

<sup>*Month 120 of two NetLogo runs, both `random-seed 1935`, every setting at its default, `show-wind?` off (it only draws). Left: `soil-conservation?` and `shelterbelts?` off. Right: the same with both on. The two differ in those two switches only. In both runs 70 of the 79 families are still farming at the end. Drawn with matplotlib from the land grids of two runs in NetLogo 7.0.4.*</sup>

![Two line charts over the years 1930 to 1940, one line for each of the seven behavior paradigms with a light band for the spread of the 30 seeds. Top: families remaining over the 79 at the start, falling slowly; black markers show the farms' 1.21 in 1935 and 0.85 in 1940, Morton County's population ratio of 0.53 in 1940, and the neighboring counties' mean of 0.73 with their range. Bottom: field patches over the number at the start, with markers for the census cropland ratios 1.36 and 1.54 (filled) and for cropland harvested alone, 0.54 and 0.59 (hollow).](info/paradigms-vs-record.png)

<sup>*Each paradigm's families and field patches over the 120 months, as ratios to month 0 (January 1930), from the 30 seeds of the experiment (1001 to 1030, default settings). The line is the mean of the seeds and the band runs from their 10th to their 90th percentile. The black markers are the census records: diamonds at the 1935 and 1940 censuses (month 60 and month 120) for farms (top) and for cropland harvested plus crop failure plus idle or fallow land (bottom, filled; cropland harvested alone is hollow); the black square is Morton County's population in 1940 over 1930, and the gray point with its bar is the mean and range of the seven neighboring counties. Drawn from the saved runs with matplotlib.*</sup>

## Run it

You need [NetLogo](https://ccl.northwestern.edu/netlogo/) 7.0.4 (free) or the [Logos app](https://github.com/well-noted/Logos). The model is `Dust-Bowl-real-place-native.nlogox`. It is one text that runs in NetLogo 7.0.4 and in the Logos app with the same numbers.

Open the file, press `setup` (the county's land and soils are read and 79 farm families claim and plow their first quarter sections), then `go`. The months run from January 1930 and the run stops at December 1939. The Info tab is inside the model file.

![The Morton County window over ten years: six frames, month 0 to month 120, from a run of this model. Native grass is green, plowed wheat gold, fields going back to grass pale green, abandoned bare soil dark gray, and the patches where a family that left had its house near black.](info/ten-years.gif)

<sup>*Ten model years, drawn with matplotlib from the land grids of one run of this model in NetLogo 7.0.4, headless: `random-seed 1935`, every setting at its default (`wind-record` "Dodge City 1935", `soil-drying-formula` "ten times faster (0.0162)", `end-with-period?` on), `show-wind?` off (it only draws), `soil-conservation?` and `shelterbelts?` off, 120 months. Each frame is the land use at that month (0, 24, 48, 72, 96, and 120), in the classes of the 3D view; the hills are shaded from the USGS elevation.*</sup>

The model reads its data from `data/` (the place, the wind, and the rain) and `dustbowl-data/` (weather by month, wheat prices and yields, interest rates, the Dodge City dust log, and the Kansas census), relative to the model file. Keep those folders beside it.

Settings to try first:

- `data-period`: the Dust Bowl decade (1930-39), or a decade without its drought to compare: the 1920s ("1920-29 (control)"), or 2013-22.

- `soil-conservation?` and `shelterbelts?`: turn them on, run the 1930s again with the same seed, and compare the **Topsoil** plot.

- `storm-wind-factor`: set it to 1.5, then to 2.5. Nothing in the record says how hard the storms blew; this is the setting that moves the result most.

- `how-families-decide`: utility, satisficing, prospect theory, Q-learning, imitation of neighbors, the consumat approach, or planned behavior.

![The land at month 0 (January 1930), month 60 (December 1934), and month 120 (December 1939), drawn as a 3D view colored by land use.](info/dust-bowl-3d-over-time.png)

<sup>*The land at month 0 (January 1930), month 60 (December 1934), and month 120 (December 1939): random-seed 1935, every other setting at its default, 3D view colored by land use. Rendered by Logos modeling software.*</sup>

![A month with dust storms (December 1934, 8 days; the amber haze is on) beside a month without (August 1931).](info/dust-bowl-3d-storm-haze.png)

<sup>*A month with dust storms (December 1934, 8 days; the amber haze is on) beside a month without (August 1931): random-seed 1935, every other setting at its default. Rendered by Logos modeling software.*</sup>

## Analysis notebook

`analysis/dustbowl-real-place-analysis.ipynb` recomputes the numbers in the Info from the shipped run data. It opens in Jupyter or in the Notebooks tab of the Logos app. The data are in `analysis/data/`, each table with a dictionary (`*.dictionary.toml`). Section 9 of the notebook compares the behavior paradigms from the 210 saved runs in `analysis/data/paradigms/` (paired differences against the default, with 95 percent intervals, and two figures). Section 9b sets each paradigm's families and field patches, as ratios to the start, against the census ratios for Morton County and its neighbors.

## Data and credits

Each file in `data/` and `dustbowl-data/` has a `.dictionary.toml` beside it with its source, the day it was fetched, and its license. The data keep their own terms.

| Data | Source |
|---|---|
| Elevation | U.S. Geological Survey, 3D Elevation Program |
| Soils | Soil Survey Staff, Natural Resources Conservation Service, USDA, Soil Survey Geographic (SSURGO) Database |
| Survey grid | Bureau of Land Management, National Public Land Survey System (provided as is; not a legal survey) |
| Wind | NOAA National Centers for Environmental Information, Global Historical Climatology Network hourly |
| Rain | NOAA, Global Historical Climatology Network - Daily |
| Farms | U.S. Bureau of the Census, Census of Agriculture, 1935 and 1940 |
| Weather, wheat, dust storms, population, prices, interest rates | `dustbowl-data/`: NOAA GHCN-Daily (Menne et al. 2012, doi:10.7289/V5D21VHZ), USDA NASS *Kansas Wheat History*, Chepil, Siddoway, and Armbrust (1963), Forstall (1995), BLS CPI via FRED, Federal Reserve and Kansas City Fed farm mortgage series |

The files in `data/` are the work of U.S. government agencies and in the public domain. The full list, with addresses and retrieval dates, is in the Info under "Credits and references". The two stills from the 1936 film *Dust Storm* (Internet Archive item CEP526) in `info/` are in the public domain, as that item's metadata states. Built with NetLogo (Wilensky, 1999).

## Cite this model

```
Tuoti, T. (2026). Dust Bowl on a Real Place: Morton County, Kansas (version 1.0.1) [NetLogo model]. GitHub: https://github.com/well-noted/dust-bowl-abm.
```

## License

Copyright 2026 Thomas Tuoti. The model (its code, its Info tab, its notes, its pictures, and its documentation) is free software under the GNU General Public License, version 3 or (at your option) any later version; see `LICENSE`. The data files keep their own terms, listed in the Info under Data.

## Contact and issues

Questions and bug reports: [github.com/well-noted/dust-bowl-abm/issues](https://github.com/well-noted/dust-bowl-abm/issues).
