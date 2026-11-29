"""Builds analysis/dustbowl-real-place-analysis.ipynb (cells only); run it with nbrun.py or Jupyter to fill in the outputs.

    python analysis/tools/build_notebook.py
"""
import pathlib
import nbformat as nbf

OUT = pathlib.Path(__file__).resolve().parents[1] / "dustbowl-real-place-analysis.ipynb"
cells = []


def md(s):
    cells.append(nbf.v4.new_markdown_cell(s.strip("\n")))


def code(s):
    cells.append(nbf.v4.new_code_cell(s.strip("\n")))


md(r"""
# Dust Bowl on a real place: the analysis behind the Info

## What this notebook does

It recomputes, from the model's saved data and saved runs, the numbers and pictures that the Info tab states about Morton County, Kansas in the 1930s: what the county's records say, what the soil and the land are like, how the wind's work is written (the wind erosion equation), what one recorded run does to the families and the land, and what a set of 240 saved runs say about wind, soil drying, soil conservation and the control decade, and what 210 saved runs say about the seven behavior paradigms. Nothing here re-runs the model.

Each section states a claim in words, computes it, shows a table or figure, and says in one sentence what it shows. A "Check against the Info" section compares each number with the value written in the Info and prints OK or DIFFERS.
""")

md(r"""
## Data

All files are in `data/`; each has a `.dictionary.toml` with its columns, source and license.

| File | What it holds | Source and license |
|---|---|---|
| `morton-county-census.csv` | Morton County's farms, land and crops at the 1930, 1935 and 1940 censuses | U.S. Census Bureau; public domain |
| `morton-patches.csv`, `morton-plss.csv` | the 2,304 patches of the 12-mile window: elevation, soil, survey names, real acres | USGS, NRCS and Bureau of Land Management; public domain |
| `dodge-city-wind-1935-months.csv`, `morton-wind-months.csv` | monthly wind at Dodge City in 1935, and in 2017 | NOAA GHCN-Hourly; public domain |
| `rain-days.csv` | rain days and rain by month at Elkhart, 1900 to 1939 | NOAA GHCN-Daily; public domain |
| `dodge_city_dust_storms_1924_1961.csv` | Dodge City's recorded dust storm days by year | Chepil, Siddoway and Armbrust (1963), Table 1 |
| `d5-per-seed.csv` | 240 saved runs: 8 settings, 30 seeds each, 120 months | model output, GPL-3.0-or-later |
| `paradigms/per-run-summary.csv`, `paradigms/per-month.csv` | 210 saved runs of the shipped paradigm tournament: 7 paradigms, 30 seeds each, 120 months; the final values of 35 metrics and the same by month | model output, GPL-3.0-or-later |
| `census_county_population_kansas_1900_1990.csv` | every Kansas county's population at each census, 1900 to 1990 (section 9b uses 1930 and 1940) | Forstall (1995), U.S. Bureau of the Census; license not stated by the source |
| `conservation-run/` | one recorded run (seed 1935, soil conservation and shelterbelts on): families, dust days and the land of each month | model output, GPL-3.0-or-later |
| `default-run/` | the default run (seed 1935, every setting at its default): families farming, families that left and dust days of each month | model output, GPL-3.0-or-later |
""")

code(r"""
import json, math, pathlib
import numpy as np
import pandas as pd
import matplotlib
import matplotlib.pyplot as plt
from matplotlib.colors import ListedColormap

plt.rcParams.update({"figure.dpi": 80, "font.size": 10, "axes.grid": True, "grid.alpha": 0.3})
BROWN, BLUE, RED, GRAY = "#8a5a2b", "#2f6db5", "#c0392b", "#7a7a7a"

census = pd.read_csv("data/morton-county-census.csv")
patches = pd.read_csv("data/morton-patches.csv")
plss = pd.read_csv("data/morton-plss.csv")
w35 = pd.read_csv("data/dodge-city-wind-1935-months.csv")
w17 = pd.read_csv("data/morton-wind-months.csv")
rain = pd.read_csv("data/rain-days.csv")
storms = pd.read_csv("data/dodge_city_dust_storms_1924_1961.csv")
d5 = pd.read_csv("data/d5-per-seed.csv")
steps = json.load(open("data/conservation-run/steps.json"))
frames = np.loadtxt("data/conservation-run/land-kind.txt", dtype=int).reshape(121, 48, 48)
rec = json.load(open("data/conservation-run/recording.json"))
dsteps = json.load(open("data/default-run/steps.json"))

checks = []
def check(name, ours, info, kind="value"):
    # "value": equal after rounding to the digits the Info prints; "bool": exact; "na": the Info number is about a run or a file not saved here
    if kind == "na":
        checks.append((name, ours, info, "NOT CHECKABLE")); return None
    if kind == "bool":
        ok = bool(ours) == bool(info)
    else:
        places = len(str(info).split(".")[1]) if "." in str(info) else 0
        ok = round(float(ours), places) == round(float(info), places)
    checks.append((name, ours, info, "OK" if ok else "DIFFERS"))
    return ok
print(len(patches), "patches;", len(d5), "saved runs;", len(steps), "months in the recorded run")
""")

md(r"""
## 1. The county in the records

**Claim.** Morton County had 393 farms in 1930, 475 in 1935 and 334 in 1940; land and buildings were worth $21.85 an acre in 1930 and $8.10 in 1940; and in 1934 more cropland failed (99,936 acres) than was harvested (75,877).
""")

code(r"""
c = census.set_index("year")
check("farms 1930", c.loc[1930, "farms"], 393); check("farms 1935", c.loc[1935, "farms"], 475); check("farms 1940", c.loc[1940, "farms"], 334)
check("value per acre 1930", c.loc[1930, "value_per_acre_dollars"], 21.85); check("value per acre 1940", c.loc[1940, "value_per_acre_dollars"], 8.10)
check("crop failure 1934 (acres)", c.loc[1935, "crop_failure_acres"], 99936); check("cropland harvested 1934 (acres)", c.loc[1935, "cropland_harvested_acres"], 75877)
check("1934: more cropland failed than was harvested", c.loc[1935, "crop_failure_acres"] > c.loc[1935, "cropland_harvested_acres"], True, "bool")
fig, ax = plt.subplots(1, 2, figsize=(9, 3.4))
ax[0].bar(["1930", "1935", "1940"], c.farms, color=BROWN); ax[0].set_ylabel("farms"); ax[0].set_title("Farms in Morton County")
ax[1].bar(["harvested\n(land use of 1934)", "failed\n(1934)"], [c.loc[1935, "cropland_harvested_acres"], c.loc[1935, "crop_failure_acres"]], color=[BLUE, RED]); ax[1].set_ylabel("acres"); ax[1].set_title("Cropland, 1934")
fig.tight_layout(); plt.show()
census[["year", "farms", "value_per_acre_dollars", "cropland_harvested_acres", "crop_failure_acres"]]
""")

md(r"""
**What it shows.** Farms rose by a fifth to 1935 and fell back to fewer than in 1930 by 1940, and in the worst year the failed land was larger than the harvested land.
""")

md(r"""
## 2. The land and its soil

**Claim.** The window is 48 by 48 patches (2,304). Elevation runs from 998 to 1,089 m. The patches are 38.6 to 40.5 real acres because the survey is not quite square. The commonest soils are Wagonbed, Richfield, Atchison and Ulysses. A whole topsoil weighs 110 to 500 kg for each square meter, about 220 on average, and the surface horizons are 13 to 20 cm thick on 92% of the patches and 7 to 33 cm overall.

A whole topsoil weighs the horizon's thickness times its density: $\text{kg/m}^2 = \text{depth (cm)} \times \text{density (g/cm}^3) \times 10$.
""")

code(r"""
mass = patches.depth_cm * patches.density_g_cm3 * 10
check("patches", len(patches), 2304)
check("lowest elevation (m)", patches.elevation_m.min(), 998); check("highest elevation (m)", patches.elevation_m.max(), 1089)
check("smallest patch (acres)", plss.acres.min(), 38.6); check("largest patch (acres)", plss.acres.max(), 40.5)
top4 = list(plss.soil.value_counts().index[:4])
check("the four commonest soils are Wagonbed, Richfield, Atchison, Ulysses", set(top4) == {"Wagonbed", "Richfield", "Atchison", "Ulysses"}, True, "bool")
check("lightest whole topsoil (kg/m2), to the nearest 10", round(mass.min(), -1), 110.0); check("heaviest whole topsoil (kg/m2), to the nearest 10", round(mass.max(), -1), 500.0)
check("average whole topsoil (kg/m2), to the nearest 10", round(mass.mean(), -1), 220.0)
share_13_20 = float(((patches.depth_cm >= 13) & (patches.depth_cm <= 20)).mean())
check("surface horizons are 13 to 20 cm thick on this share of the patches (percent)", round(100 * share_13_20), 92)
check("thinnest surface horizon (cm)", patches.depth_cm.min(), 7); check("thickest surface horizon (cm)", patches.depth_cm.max(), 33)
fig, ax = plt.subplots(1, 3, figsize=(10.5, 3.2))
ax[0].hist(patches.elevation_m, bins=30, color=BROWN); ax[0].set_xlabel("elevation (m)"); ax[0].set_ylabel("patches")
ax[1].hist(patches.depth_cm, bins=range(5, 36), color=BLUE); ax[1].set_xlabel("surface horizon thickness (cm)")
ax[2].hist(mass, bins=30, color=GRAY); ax[2].set_xlabel("whole topsoil (kg per m$^2$)")
fig.tight_layout(); plt.show()
pd.DataFrame({"value": [patches.elevation_m.min(), patches.elevation_m.max(), plss.acres.min(), plss.acres.max(), patches.depth_cm.min(), patches.depth_cm.max(),
                        share_13_20, mass.min(), mass.max(), mass.mean()]},
             index=["lowest elevation (m)", "highest elevation (m)", "smallest patch (acres)", "largest patch (acres)", "thinnest surface horizon (cm)", "thickest surface horizon (cm)",
                    "share of patches with a 13 to 20 cm horizon", "lightest whole topsoil (kg/m2)", "heaviest (kg/m2)", "average (kg/m2)"]).round(3)
""")

md(r"""
**What it shows.** Elevation, patch size, the soils, the topsoil weights and the horizon thickness agree with the Info. The surface horizons are 13 to 20 cm thick on 92% of the patches and 7 to 33 cm overall.
""")

md(r"""
## 3. The wind

**Claim.** No wind speeds were recorded in Morton County in the 1930s, so the model uses Dodge City's. Dodge City's spring of 1935 was windier than its spring of 2017: April's mean wind was 7.9 m/s against 6.8.
""")

code(r"""
check("April mean wind, Dodge City 1935 (m/s)", w35.mean_speed_ms[3], 7.9); check("April mean wind, 2017 (m/s)", w17.mean_speed_ms[3], 6.8)
check("1935's spring (March to May) windier than 2017's", w35.mean_speed_ms[2:5].mean() > w17.mean_speed_ms[2:5].mean(), True, "bool")
fig, ax = plt.subplots(figsize=(6.4, 3.4))
ax.plot(w35.month, w35.mean_speed_ms, "-o", color=BROWN, label="1935"); ax.plot(w17.month, w17.mean_speed_ms, "-o", color=BLUE, label="2017")
ax.set_xlabel("month"); ax.set_ylabel("mean wind speed (m/s)"); ax.set_xticks(range(1, 13)); ax.legend(); plt.show()
pd.DataFrame({"1935": w35.mean_speed_ms, "2017": w17.mean_speed_ms}, index=range(1, 13)).round(2).T
""")

md(r"""
**What it shows.** The 1935 record is windier than 2017's in the spring months, by about 1.1 m/s in April.
""")

md(r"""
## 4. Dust storm days

**Claim.** Dodge City recorded 483 days with dust from 1930 to 1939, and its dustiest year was 1937 (123 days, against 51 in 1935). The model's rule is a year's storm days about 654 times the square of the last 36 months' rain shortfall (1 less their rain as a share of normal): near none in a normal decade, about 70 a year a third below normal.
""")

code(r"""
s = storms[(storms.year >= 1930) & (storms.year <= 1939)].set_index("year")
check("Dodge City dust storm days 1930 to 1939", s.dust_storm_days_actual.sum(), 483)
check("1937 is the dustiest year", s.dust_storm_days_actual.idxmax() == 1937, True, "bool")
check("1937 had 123 days", s.loc[1937, "dust_storm_days_actual"], 123); check("1935 had 51 days", s.loc[1935, "dust_storm_days_actual"], 51)
rule = lambda shortfall: 654 * shortfall ** 2
check("the rule gives about 70 days a year for a rain shortfall of a third (to the nearest 10)", round(rule(1 / 3), -1), 70.0)
fig, ax = plt.subplots(1, 2, figsize=(10, 3.4))
ax[0].bar(s.index - 0.2, s.dust_storm_days_actual, width=0.4, color=BROWN, label="recorded"); ax[0].bar(s.index + 0.2, s.dust_storm_days_predicted, width=0.4, color=BLUE, label="the table's prediction")
ax[0].set_xlabel("year"); ax[0].set_ylabel("dust storm days"); ax[0].legend(fontsize=8); ax[0].set_title("Dodge City, 1930 to 1939")
sf = np.linspace(0, 0.5, 51); ax[1].plot(sf * 100, rule(sf), color=RED); ax[1].set_xlabel("rain shortfall over the last 36 months (percent below normal)"); ax[1].set_ylabel("dust storm days a year")
ax[1].set_title("The rule: 654 times the shortfall squared")
fig.tight_layout(); plt.show()
pd.DataFrame({"shortfall": ["10%", "20%", "28%", "one third", "40%"], "days a year": [rule(0.1), rule(0.2), rule(0.28), rule(1/3), rule(0.4)]}).round(1).set_index("shortfall").T
""")

md(r"""
**What it shows.** The recorded count and the dustiest year agree with the Info. The rule as written gives about 73 days a year for a shortfall of a third, which the Info states as about 70.
""")

md(r"""
## 5. The wind's work: the equation

**Claim.** The most soil the wind can carry over a meter of width, and the critical field length, follow from the product $x$ of five factors:

$$x = \mathrm{WF}\cdot \mathrm{EF}\cdot \mathrm{SCF}\cdot K^{\prime}\cdot \mathrm{COG}$$

$$Q_{\max} = 109.8\,x, \qquad s = 150.71\,x^{-0.3711}, \qquad Q(d) = Q_{\max}\left(1 - e^{-(d/s)^{2}}\right)$$

with $Q_{\max}$ in kg per meter of width and $s$ in meters. Over bare ground the wind picks soil up until it is full: $Q(d)$ rises from zero at the field's edge to $Q_{\max}$, and the larger the factor $x$, the more it can carry and the shorter the distance in which it fills.
""")

code(r"""
Qmax = lambda x: 109.8 * x
sfun = lambda x: 150.71 * x ** -0.3711
Q = lambda d, x: Qmax(x) * (1 - np.exp(-(d / sfun(x)) ** 2))
d = np.linspace(0, 400, 401)
fig, ax = plt.subplots(1, 2, figsize=(10, 3.6))
for x, col in ((0.2, BLUE), (0.5, BROWN), (1.0, RED)):
    ax[0].plot(d, Q(d, x), color=col, label=f"x = {x}"); ax[0].axhline(Qmax(x), color=col, lw=0.8, ls=":")
ax[0].set_xlabel("distance downwind of the field's edge, d (m)"); ax[0].set_ylabel("soil carried, Q (kg per m of width)"); ax[0].legend()
xs = np.linspace(0.05, 2, 100); ax[1].plot(xs, sfun(xs), color=BROWN); ax[1].set_xlabel("x"); ax[1].set_ylabel("critical field length, s (m)")
fig.tight_layout(); plt.show()
x0 = 0.5
check("at d = s the wind has filled 1 - 1/e of Qmax", abs(Q(sfun(x0), x0) / Qmax(x0) - (1 - math.exp(-1))) < 1e-12, True, "bool")
check("a larger x carries more and fills in a shorter distance", Qmax(1.0) > Qmax(0.5) and sfun(1.0) < sfun(0.5), True, "bool")
pd.DataFrame({"x": [0.2, 0.5, 1.0], "Qmax (kg/m)": [Qmax(v) for v in (0.2, 0.5, 1.0)], "s (m)": [sfun(v) for v in (0.2, 0.5, 1.0)]}).round(2).set_index("x").T
""")

md(r"""
**What it shows.** The curves have the shape the Info describes: the wind gains soil quickly at first, then levels off at $Q_{\max}$, and a bigger factor $x$ means both more soil and a shorter filling distance.
""")

md(r"""
## 6. How fast soil dries after rain

**Claim.** Fryrear, Chen and Lester (2001) print the evaporation coefficient as 0.00162; every other printing, and the original, give 0.0162. The equation has the form of Hargreaves's radiation formula, whose coefficient is 0.0135: 0.0162 is that times 1.2, and 0.00162 is a tenth of 0.0162.
""")

code(r"""
check("0.0135 times 1.2 equals 0.0162", abs(0.0135 * 1.2 - 0.0162) < 1e-12, True, "bool")
check("0.00162 is a tenth of 0.0162", abs(0.0162 / 10 - 0.00162) < 1e-12, True, "bool")
pd.DataFrame({"coefficient": [0.0135, 0.0162, 0.00162], "relative to 0.0162": [0.0135 / 0.0162, 1.0, 0.1]}, index=["Hargreaves's", "default (and the original)", "as one paper prints it"]).round(4)
""")

md(r"""
**What it shows.** The arithmetic of the argument holds. (The Info's April and May evaporation at Garden City needs radiation data the model does not ship; see "Limits".)
""")

md(r"""
## 7. One recorded run: the families and the land

**Claim.** The run is `random-seed 1935` with every setting at its default; the families that can no longer carry their debt leave, and the land they leave turns dark gray with their house site near black. The Info's pictures say 79 families begin and 70 of 79 are still farming at the end, and the land is shown at months 0, 24, 48, 72, 96 and 120. The saved run is the one with soil conservation and shelterbelts on.
""")

code(r"""
farm = np.array([x["counts"][0]["part"] for x in steps])
year = [x["shows"]["year"] for x in steps]
dust = np.array([int(x["shows"]["dust-days-this-month"]) for x in steps])
left = pd.Series({y: int(sum(farm[i-1] - farm[i] for i in range(1, 121) if year[i] == y)) for y in sorted(set(year))})
left = left[left > 0]
dust_by_year = pd.Series({y: int(sum(dust[i] for i in range(121) if year[i] == y)) for y in sorted(set(year))})
check("families at the start", farm[0], 79); check("families still farming at month 120 (this run, conservation on)", farm[120], 70)
check("house sites (land class 4) at month 120 equal the families that left", int((frames[120] == 4).sum()) == int(farm[0] - farm[120]), True, "bool")
fig, ax = plt.subplots(1, 3, figsize=(11, 3.4))
ax[0].plot(range(121), farm, color=BROWN); ax[0].set_xlabel("month"); ax[0].set_ylabel("families still farming"); ax[0].set_title("Families")
ax[1].bar(dust_by_year.index, dust_by_year.values, color=RED); ax[1].set_ylabel("dust storm days"); ax[1].tick_params(axis="x", rotation=60); ax[1].set_title("Model's dust storm days")
cm = ListedColormap(["#5f8f3e", "#dcae3c", "#6ec3a0", "#56565e", "#1c1a1a"])
share = np.array([[np.mean(f == k) for k in range(5)] for f in frames])
for k, (nm, col) in enumerate(zip(["prairie grass", "plowed wheat", "going back to grass", "abandoned", "house site"], ["#5f8f3e", "#dcae3c", "#6ec3a0", "#56565e", "#1c1a1a"])):
    ax[2].plot(range(121), share[:, k] * 100, color=col, label=nm)
ax[2].set_xlabel("month"); ax[2].set_ylabel("share of patches (percent)"); ax[2].legend(fontsize=7); ax[2].set_title("Land use")
fig.tight_layout(); plt.show()
fig, ax = plt.subplots(1, 6, figsize=(11, 2.3))
for a, m in zip(ax, (0, 24, 48, 72, 96, 120)):
    a.imshow(frames[m], cmap=cm, vmin=0, vmax=4, interpolation="nearest"); a.set_title(f"month {m}", fontsize=8); a.axis("off")
fig.tight_layout(); plt.show()
pd.DataFrame({"families that left": left, "dust storm days": dust_by_year}).fillna(0).astype(int).T
""")

md(r"""
**What it shows.** In this recorded run 9 of the 79 families leave by December 1939, their fields turn to abandoned land and each leaves one near-black house site. The Info's list of which years the families left belongs to the default run (the conservation switches off), which section 7b checks.
""")

md(r"""
## 7b. The default run: when the families left

**Claim.** The Info says of the default run (`random-seed 1935`, `wind-record` "Dodge City 1935", `soil-drying-formula` "ten times faster (0.0162)", `end-with-period?` on, `soil-conservation?` and `shelterbelts?` off, 120 months): "Nine families left: three in 1934, one in 1935, three in 1937, and two in 1938", and 70 of the 79 families are still farming at the end. The run was made with the model in NetLogo 7.0.4 (`data/default-run/`).
""")

code(r"""
def by_year(st):
    farm = [x["counts"][0]["part"] for x in st]; yr = [x["shows"]["year"] for x in st]
    lf = pd.Series({y: int(sum(farm[i-1] - farm[i] for i in range(1, 121) if yr[i] == y)) for y in sorted(set(yr))})
    dd = pd.Series({y: int(sum(int(st[i]["shows"]["dust-days-this-month"]) for i in range(121) if yr[i] == y)) for y in sorted(set(yr))})
    return farm, lf, dd
dfarm, dleft, ddust = by_year(dsteps)
tab = pd.DataFrame({"families that left": dleft, "dust storm days": ddust}).astype(int)
tab.loc["total"] = tab.sum()
tab.loc["farming at month 120"] = [int(dfarm[120]), ""]
info_left = {"1934": 3, "1935": 1, "1937": 3, "1938": 2}
got = {k: int(v) for k, v in dleft.items() if v > 0}
check("Nine families left: by year (default run) " + str(got), got == info_left, True, "bool")
check("Nine families left: the total (default run)", int(dleft.sum()), 9)
check("70 of the 79 still farming at month 120 (default run)", dfarm[120], 70)
fig, ax = plt.subplots(1, 2, figsize=(9, 3.2))
ax[0].plot(range(121), dfarm, color=BROWN)
ax[0].set_xlabel("month"); ax[0].set_ylabel("families still farming"); ax[0].set_title("Default run: families", fontsize=9)
ax[1].bar(ddust.index.astype(int), ddust.values, color=RED)
ax[1].set_ylabel("dust storm days"); ax[1].set_title("Default run: dust storm days a year", fontsize=9)
fig.tight_layout(); plt.show()
tab
""")

md(r"""
**What it shows.** The default run leaves exactly the Info's families: nine, three in 1934, one in 1935, three in 1937 and two in 1938, and 70 of the 79 are still farming.
""")

md(r"""
## 8. The 240 saved runs: wind, soil drying, conservation and the control decade

**Claim.** Eight settings, 30 seeds each (11 to 40), 120 months: the model as it ships; storm wind 1.5 and 2.5 times the month's mean; soil drying as printed (0.00162); Dodge City's 2017 wind; 10% of what is lifted going into the air; the 1920s control decade; and soil conservation with shelterbelts on. The 1920s have far fewer dust storm days and far fewer departures; raising the storm wind raises soil taken; and with conservation on, the soil taken and the families that leave both go down a little. The seeds differ, so a difference counts only when it is several standard errors of the mean.

Soil taken is in kilograms per square meter of the whole window: `eroded_kg` divided by the window's area, $2304 \times 402.336^2\ \text{m}^2$.
""")

code(r"""
AREA = 2304 * 402.336 ** 2
d5["soil_kg_m2"] = d5.eroded_kg / AREA
d5["left_pct"] = 100 * d5.departures / d5.start_homesteads
order = ["base", "storm-1.5", "storm-2.5", "drying-printed", "2017", "dust-10", "1920s", "conservation"]
g = d5.groupby("variant")
t = pd.DataFrame({"runs": g.size(), "families that left (%)": g.left_pct.mean(), "dust storm days": g.storm_days.mean(), "soil taken (kg/m2)": g.soil_kg_m2.mean(),
                  "soil taken, SE": g.soil_kg_m2.std() / np.sqrt(g.size()), "worn below half (patches)": g.worn_out_patches.mean()}).loc[order]
# the three columns of the model's README table, as printed there
readme = {"base": (16, 473, 27.5), "storm-1.5": (10, 470, 11.2), "storm-2.5": (24, 468, 54.6), "drying-printed": (12, 467, 22.3),
          "2017": (11, 475, 20.3), "dust-10": (12, 470, 23.8), "1920s": (3, 32, 6.1), "conservation": (13, 471, 24.8)}
ok = sum(round(t.loc[v, "families that left (%)"]) == r[0] and round(t.loc[v, "dust storm days"]) == r[1] and round(t.loc[v, "soil taken (kg/m2)"], 1) == r[2] for v, r in readme.items())
check("rows of the README's table reproduced (families that left, storm days, soil taken), of 8", ok, 8)
dsoil = d5[d5.variant == "base"].soil_kg_m2.mean() - d5[d5.variant == "conservation"].soil_kg_m2.mean()
se = math.sqrt(d5[d5.variant == "base"].soil_kg_m2.var() / 30 + d5[d5.variant == "conservation"].soil_kg_m2.var() / 30)
check("conservation takes less soil than the default (difference over 2 standard errors)", dsoil > 2 * se, True, "bool")
check("the 1920s control: far fewer dust storm days than the 1930s", t.loc["1920s", "dust storm days"] < 0.1 * t.loc["base", "dust storm days"], True, "bool")
fig, ax = plt.subplots(1, 3, figsize=(11, 3.6))
lab = [v.replace("drying-printed", "dries slower").replace("conservation", "conserve") for v in order]
for a, col, ttl in zip(ax, ["families that left (%)", "dust storm days", "soil taken (kg/m2)"], ["Families that left (%)", "Dust storm days in ten years", "Soil taken (kg per m$^2$)"]):
    a.barh(lab, t[col], color=[BROWN if v == "base" else (BLUE if v == "conservation" else GRAY) for v in order]); a.invert_yaxis(); a.set_title(ttl, fontsize=9)
fig.tight_layout(); plt.show()
t.round(2)
""")

md(r"""
**What it shows.** Soil taken and families that leave rise with the storm wind and fall in the 1920s control; soil conservation and shelterbelts lower both a little; the means reproduce the table in the model's README.
""")

md(r"""
## 9. The behavior paradigms

**Claim.** The experiment "Homesteads paradigm tournament" runs each of the seven behavior paradigms (`how-families-decide`) with the same 30 seeds (1001 to 1030) for 120 months, every other setting at its default. `random-utility` is the model's default (the first choice of the `how-families-decide` chooser). The families left at month 120, the land in field, retired and abandoned use, and the families' debt differ between paradigms, by more than the spread between seeds within a paradigm for most pairs of paradigms, not for all.

The paradigms' choices draw random numbers, and they do not draw the same ones, so the same seed gives slightly different weather in different paradigms: the dust storm days and the topsoil in the table below are nearly the same across paradigms, not identical. The comparison is paired by seed, but not paired exactly in the weather.

Paired differences are each paradigm minus `random-utility` for the same seed (30 pairs). The 95 percent interval is the mean of the 30 differences plus or minus $t\,s/\sqrt{30}$, with $t = 2.045$ (the 0.975 quantile of the t distribution with 29 degrees of freedom) and $s$ the standard deviation of the differences.
""")

code(r"""
pr = pd.read_csv("data/paradigms/per-run-summary.csv")
pm = pd.read_csv("data/paradigms/per-month.csv")
PARADIGMS = ["random-utility", "satisficing", "prospect-theory", "q-learning", "cultural-imitation", "consumat", "planned-behavior"]
COL = {"families left": "count homesteads", "departures": "departures",
       "field patches": 'count patches with [ land-use = "field" ]', "retired patches": 'count patches with [ land-use = "retired" ]',
       "abandoned patches": 'count patches with [ land-use = "abandoned" ]',
       "mean debt": "ifelse-value any? homesteads [ mean [ debt ] of homesteads ] [ 0 ]",
       "storm days": "storms-total", "mean topsoil": "mean [ topsoil ] of patches"}
pm = pm.rename(columns={COL["departures"]: "departures"})
pr = pr.rename(columns={v: k for k, v in COL.items()})
T975 = 2.045  # the 0.975 quantile of t with 29 degrees of freedom
print(len(pr), "runs;", sorted(pr.groupby("paradigm").size().unique()), "seeds each; seeds", pr.seed.min(), "to", pr.seed.max(), "; final month", list(pr.final_step.unique()))
g = pr.groupby("paradigm")
means = pd.DataFrame({k: g[k].mean() for k in COL}).loc[PARADIGMS]
sds = pd.DataFrame({k: g[k].std() for k in COL}).loc[PARADIGMS]
cell = pd.DataFrame(index=PARADIGMS)
for k in COL:
    dec = 0 if k == "mean debt" else (3 if k == "mean topsoil" else 1)
    cell[k] = [f"{m:.{dec}f} ({s:.{dec}f})" for m, s in zip(means[k], sds[k])]
cell.index.name = "mean (SD) over 30 seeds"
cell
""")

code(r"""
# paired differences against the default paradigm, by seed
base = pr[pr.paradigm == "random-utility"].set_index("seed").sort_index()
MEASURES = ["departures", "field patches", "retired patches", "mean debt"]
rows = []
for p in PARADIGMS[1:]:
    o = pr[pr.paradigm == p].set_index("seed").sort_index()
    assert list(o.index) == list(base.index)
    for k in MEASURES:
        x = (o[k] - base[k]).values
        half = T975 * x.std(ddof=1) / math.sqrt(len(x))
        rows.append((p, k, x.mean(), x.mean() - half, x.mean() + half))
paired = pd.DataFrame(rows, columns=["paradigm", "measure", "mean", "low", "high"])
paired["excludes 0"] = (paired.low > 0) | (paired.high < 0)
pk = paired.set_index(["paradigm", "measure"])
show = pd.DataFrame(index=PARADIGMS[1:])
for k in MEASURES:
    dec = 0 if k == "mean debt" else 1
    show[k] = [f"{pk.loc[(p, k), 'mean']:+.{dec}f} [{pk.loc[(p, k), 'low']:+.{dec}f}, {pk.loc[(p, k), 'high']:+.{dec}f}]" for p in PARADIGMS[1:]]
show.index.name = "minus random-utility: mean difference [95% interval]"
show
""")

code(r"""
CLR = {"random-utility": "#555555", "satisficing": "#c0392b", "prospect-theory": "#2f6db5", "q-learning": "#8a5a2b",
       "cultural-imitation": "#7b4fa3", "consumat": "#2e8b57", "planned-behavior": "#d98e04"}
fig, ax = plt.subplots(figsize=(7.4, 4.2))
mm = pm.groupby(["paradigm", "step"]).departures.mean().unstack(0)
for p in PARADIGMS:
    ax.plot(mm.index, mm[p], color=CLR[p], lw=2.4 if p == "random-utility" else 1.6, ls="--" if p == "random-utility" else "-", label=p)
ax.set_xlabel("month (0 is the start of 1930)"); ax.set_ylabel("families that have left (mean of 30 seeds)")
ax.set_title("Families that have left, by paradigm", fontsize=10); ax.legend(fontsize=8, ncol=2); fig.tight_layout(); plt.show()
""")

md(r"""
**Figure (a).** Families that have left, month by month, as the mean of the 30 seeds for each paradigm. The dashed line is the default paradigm, `random-utility`.
""")

code(r"""
fig, ax = plt.subplots(figsize=(7.4, 4.2))
bottom = np.zeros(len(PARADIGMS))
for k, col, nm in (("field patches", "#dcae3c", "field"), ("retired patches", "#6ec3a0", "retired (going back to grass)"), ("abandoned patches", "#56565e", "abandoned")):
    ax.bar(range(len(PARADIGMS)), means[k].values, bottom=bottom, color=col, label=nm); bottom += means[k].values
ax.set_xticks(range(len(PARADIGMS))); ax.set_xticklabels([p.replace("-", "\n") for p in PARADIGMS], fontsize=8)
ax.set_ylabel("patches at month 120 (mean of 30 seeds)"); ax.set_title("Land use at month 120, by paradigm", fontsize=10); ax.legend(fontsize=8, loc="lower right"); fig.tight_layout(); plt.show()
""")

md(r"""
**Figure (b).** The land in field, retired and abandoned use at month 120, stacked, as the mean of the 30 seeds for each paradigm. The rest of the 2,304 patches is prairie grass and the families' house sites.
""")

code(r"""
# the numbers the Info's section "Comparing paradigms" states, checked against the table and the paired differences above
INFO = {  # paradigm: families left, departures, field, retired, abandoned, mean debt
    "random-utility": ("67.5", "11.5", "1008.9", "334.1", "154.3", "1791"),
    "satisficing": ("62.8", "16.2", "1194.8", "254.7", "155.1", "2467"),
    "prospect-theory": ("76.1", "2.9", "748.5", "499.1", "42.4", "232"),
    "q-learning": ("68.2", "10.8", "1348.3", "149.1", "121.7", "1450"),
    "cultural-imitation": ("70.3", "8.7", "1298.0", "150.5", "102.4", "799"),
    "consumat": ("72.2", "6.8", "1698.9", "8.8", "126.3", "850"),
    "planned-behavior": ("72.4", "6.6", "916.7", "340.8", "76.8", "401"),
}
for p, vals in INFO.items():
    for k, v in zip(["families left", "departures", "field patches", "retired patches", "abandoned patches", "mean debt"], vals):
        check(f"paradigms: {p}, {k} at month 120 (mean of 30 seeds)", means.loc[p, k], v)
check("paradigms: 210 runs, 30 seeds each (1001 to 1030), 120 months", len(pr) == 210 and set(pr.groupby("paradigm").size()) == {30} and pr.seed.min() == 1001 and pr.seed.max() == 1030 and set(pr.final_step) == {120}, True, "bool")
check("paradigms: random-utility is the default (first choice of the chooser)", PARADIGMS[0] == "random-utility", True, "bool")
check("paradigms: storm days, lowest mean over the paradigms", means["storm days"].min(), "462")
check("paradigms: storm days, highest mean over the paradigms", means["storm days"].max(), "475")
check("paradigms: mean topsoil, lowest mean over the paradigms", means["mean topsoil"].min(), "0.976")
check("paradigms: mean topsoil, highest mean over the paradigms", means["mean topsoil"].max(), "0.981")
check("paradigms: fewest departures is prospect-theory", means.departures.idxmin() == "prospect-theory", True, "bool")
check("paradigms: most departures is satisficing", means.departures.idxmax() == "satisficing", True, "bool")
check("paradigms: least debt is prospect-theory", means["mean debt"].idxmin() == "prospect-theory", True, "bool")
check("paradigms: most debt is satisficing", means["mean debt"].idxmax() == "satisficing", True, "bool")
check("paradigms: departures, SD within a paradigm, smallest", sds.departures.min(), "1.8")
check("paradigms: departures, SD within a paradigm, largest", sds.departures.max(), "3.5")
check("paradigms: departures, gap between the highest and lowest paradigm", means.departures.max() - means.departures.min(), "13.3")
check("paradigms: the gap is larger than every SD", means.departures.max() - means.departures.min() > sds.departures.max(), True, "bool")
check("paradigms: departures, interval excludes 0 for all but q-learning", sorted(p for p in PARADIGMS[1:] if pk.loc[(p, "departures"), "excludes 0"]) == sorted(set(PARADIGMS[1:]) - {"q-learning"}), True, "bool")
check("paradigms: mean debt, interval excludes 0 for all six", all(pk.loc[(p, "mean debt"), "excludes 0"] for p in PARADIGMS[1:]), True, "bool")
check("paradigms: prospect-theory minus default, departures, mean difference", pk.loc[("prospect-theory", "departures"), "mean"], "-8.7")
check("paradigms: prospect-theory minus default, departures, interval low", pk.loc[("prospect-theory", "departures"), "low"], "-10.0")
check("paradigms: prospect-theory minus default, departures, interval high", pk.loc[("prospect-theory", "departures"), "high"], "-7.3")
check("paradigms: satisficing minus default, departures, mean difference", pk.loc[("satisficing", "departures"), "mean"], "4.7")
check("paradigms: satisficing minus default, departures, interval low", pk.loc[("satisficing", "departures"), "low"], "3.0")
check("paradigms: satisficing minus default, departures, interval high", pk.loc[("satisficing", "departures"), "high"], "6.3")
check("paradigms: q-learning minus default, departures, mean difference", pk.loc[("q-learning", "departures"), "mean"], "-0.7")
check("paradigms: q-learning minus default, departures, interval low", pk.loc[("q-learning", "departures"), "low"], "-2.4")
check("paradigms: q-learning minus default, departures, interval high", pk.loc[("q-learning", "departures"), "high"], "1.0")
""")

md(r"""
**What it shows.** Under the model's default settings the seven paradigms end the 120 months in different places. In the table the fewest departures and the least debt are `prospect-theory`'s, and the most are `satisficing`'s. Against the default paradigm the intervals for departures exclude zero for every paradigm but `q-learning`, and for mean debt for all six. The spread between seeds within a paradigm is a few families, smaller than the gap between the lowest and the highest paradigm but not smaller than every gap between neighbors. The dust storm days and the topsoil are nearly the same across paradigms, not equal, as noted above. The paradigms were not calibrated to Morton County's records, and only the state at month 120 is compared; the figures describe the model, not real families.
""")

md(r"""
## 9b. The paradigms against the county's records

**Claim.** Each paradigm's 30 runs can be set beside the records the model ships, as ratios to the start of the period, the way the **Homesteads** plot sets Morton County's population at the censuses against the 79 families at the start.

- **The dates.** Month 0 is January 1930 and stands for the 1930 censuses; month 60 (December 1934) for the Census of Agriculture of 1935 (its land-use year is 1934); month 120 (December 1939) for 1940 (land-use year 1939). Population has two dates, 1930 and 1940; the file has none for 1935.
- **Families.** The model's families remaining over its 79 at the start, against the county's farms (475 in 1935 and 334 in 1940, over 393 in 1930) and against the population of 1940 over 1930, for Morton County and for a region.
- **The region.** The Kansas counties of the file in the southwest corner around Morton County: Stanton and Stevens, which border Morton, and the next ring, Grant, Haskell, Seward, Hamilton and Kearny. Gray, Clark and the counties around Dodge City are left out as too far from the corner. The region's value is the mean of its seven counties' ratios, with their range.
- **Fields.** The model's `field` patches are plowed patches, whether or not a crop is harvested from them. The Census of Agriculture's cropland harvested leaves out the land where the crop failed and the land lying idle or fallow, which were plowed too. The closer record to a plowed patch is the land in crops and fallow: cropland harvested, crop failure and idle or fallow land added (163,214 acres in the 1929 land-use year, 221,998 in 1934, 251,500 in 1939). The ratio of cropland harvested alone (0.54 and 0.59) is shown as well. Neither is a patch count: a field patch is a 40-acre patch, and the model's families may plow land that no record counts as cropland.
- **The gap** is the model's ratio minus the record's, for each of the 30 seeds; the table gives its mean and a 95 percent interval (the t interval, 2.045, over the 30 gaps).

The paradigms were not calibrated to these records. The census gives farms and cropland at three dates and population at two; population counts every resident, not only farm families; and a ratio that matches the record's is not evidence that a paradigm describes real families.
""")

code(r"""
cen = pd.read_csv("data/morton-county-census.csv").set_index("year")
kpop = pd.read_csv("data/census_county_population_kansas_1900_1990.csv", dtype={"fips": str}).set_index("name")
REGION = ["Stanton County", "Stevens County", "Grant County", "Haskell County", "Seward County", "Hamilton County", "Kearny County"]
pratio = kpop.pop1940 / kpop.pop1930
cropland = cen.cropland_harvested_acres + cen.crop_failure_acres + cen.idle_fallow_acres
rec = {"farms 1935/1930": cen.farms[1935] / cen.farms[1930], "farms 1940/1930": cen.farms[1940] / cen.farms[1930],
       "population 1940/1930, Morton": pratio["Morton County"], "population 1940/1930, region mean": pratio[REGION].mean(),
       "population 1940/1930, region lowest": pratio[REGION].min(), "population 1940/1930, region highest": pratio[REGION].max(),
       "cropland and fallow 1934/1929": cropland[1935] / cropland[1930], "cropland and fallow 1939/1929": cropland[1940] / cropland[1930],
       "cropland harvested 1934/1929": cen.cropland_harvested_acres[1935] / cen.cropland_harvested_acres[1930],
       "cropland harvested 1939/1929": cen.cropland_harvested_acres[1940] / cen.cropland_harvested_acres[1930]}
print("record ratios used:")
print(pd.Series(rec).round(3).to_string())
print("region:", ", ".join(f"{c.replace(' County', '')} {pratio[c]:.3f}" for c in REGION), "; population 1930 and 1940 of Morton:", int(kpop.pop1930["Morton County"]), int(kpop.pop1940["Morton County"]))
""")

code(r"""
# the model's ratios to month 0, per run
FAM, FLD = COL["families left"], COL["field patches"]
at = {s: pm[pm.step == s].set_index(["paradigm", "seed"]) for s in (0, 60, 120)}
assert at[0][FLD].nunique() == 1 and at[0][FAM].nunique() == 1
ratio = pd.DataFrame({"families, month 60": at[60][FAM] / at[0][FAM], "families, month 120": at[120][FAM] / at[0][FAM],
                      "field patches, month 60": at[60][FLD] / at[0][FLD], "field patches, month 120": at[120][FLD] / at[0][FLD]})
RECORD = {"families, month 60": rec["farms 1935/1930"], "families, month 120": rec["farms 1940/1930"],
          "field patches, month 60": rec["cropland and fallow 1934/1929"], "field patches, month 120": rec["cropland and fallow 1939/1929"]}
rg = ratio.groupby("paradigm")
rmean = rg.mean().loc[PARADIGMS]; rsd = rg.std().loc[PARADIGMS]
gap_rows = {}
for k, v in RECORD.items():
    for p in PARADIGMS:
        x = ratio.loc[p, k].values - v
        h = T975 * x.std(ddof=1) / math.sqrt(len(x))
        gap_rows[(p, k)] = (x.mean(), x.mean() - h, x.mean() + h)
gap = pd.DataFrame(gap_rows, index=["gap", "low", "high"]).T
out = pd.DataFrame(index=PARADIGMS)
for k, v in RECORD.items():
    out[k] = [f"{rmean.loc[p, k]:.3f} ({rsd.loc[p, k]:.3f}); gap {gap.loc[(p, k), 'gap']:+.3f} [{gap.loc[(p, k), 'low']:+.3f}, {gap.loc[(p, k), 'high']:+.3f}]" for p in PARADIGMS]
out.index.name = "mean (SD) of the model's ratio; gap to the record [95% interval]"
out.loc["the record's ratio"] = [f"{v:.3f}" for v in RECORD.values()]
out
""")

code(r"""
# the same against the records the model does not match on the same footing: harvested cropland and population
extra = pd.DataFrame(index=PARADIGMS)
extra["field, month 60 / cropland harvested 1934/1929"] = [f"{rmean.loc[p, 'field patches, month 60'] - rec['cropland harvested 1934/1929']:+.3f}" for p in PARADIGMS]
extra["field, month 120 / cropland harvested 1939/1929"] = [f"{rmean.loc[p, 'field patches, month 120'] - rec['cropland harvested 1939/1929']:+.3f}" for p in PARADIGMS]
extra["families, month 120 minus population 1940/1930, Morton"] = [f"{rmean.loc[p, 'families, month 120'] - rec['population 1940/1930, Morton']:+.3f}" for p in PARADIGMS]
extra["families, month 120 minus population 1940/1930, region mean"] = [f"{rmean.loc[p, 'families, month 120'] - rec['population 1940/1930, region mean']:+.3f}" for p in PARADIGMS]
extra.index.name = "gap of the mean ratio to the record"
extra
""")

code(r"""
fig, axs = plt.subplots(2, 2, figsize=(9.6, 6.4), sharex=True)
rng = np.random.default_rng(0)
for j, month in enumerate((60, 120)):
    for i, (what, key, ylab) in enumerate((("families", f"families, month {month}", "families remaining / at the start"),
                                           ("field patches", f"field patches, month {month}", "field patches / at the start"))):
        ax = axs[i, j]
        for q, p in enumerate(PARADIGMS):
            v = ratio.loc[p, key].values
            ax.scatter(q + rng.uniform(-0.18, 0.18, len(v)), v, s=7, color=CLR[p], alpha=0.35)
            ax.errorbar(q, v.mean(), yerr=v.std(ddof=1), fmt="o", color=CLR[p], ms=6, capsize=3, mec="black", mew=0.6)
        ax.axhline(RECORD[key], color="black", ls="--", lw=1.2, label="farms" if i == 0 else "cropland and fallow")
        if i == 0 and month == 120:
            ax.axhline(rec["population 1940/1930, Morton"], color="#7a7a7a", ls=":", lw=1.4, label="population, Morton")
            ax.axhspan(rec["population 1940/1930, region lowest"], rec["population 1940/1930, region highest"], color="#7a7a7a", alpha=0.18, label="population, region's counties")
        if i == 1:
            ax.axhline(rec[f"cropland harvested {1934 if month == 60 else 1939}/1929"], color="#c0392b", ls=":", lw=1.2, label="cropland harvested")
        ax.legend(fontsize=7, loc="best"); ax.set_ylabel(ylab, fontsize=8)
        ax.set_title(("1935" if month == 60 else "1940") + f" (month {month}): " + what, fontsize=9)
for ax in axs[1]:
    ax.set_xticks(range(len(PARADIGMS))); ax.set_xticklabels([p.replace("-", "\n") for p in PARADIGMS], fontsize=7)
fig.tight_layout(); plt.show()
""")

md(r"""
**Figure (c).** The model's ratio to month 0 for each paradigm (the large point is the mean of the 30 seeds, the bar one standard deviation, the small points the seeds), against the record: the dashed line is the census ratio used for the comparison, and the dotted or shaded lines are the other records (for population, Morton County's value and the range over the region's seven counties).
""")

md(r"""
**The paradigms against the record, month by month.** Figure (d) draws each paradigm's families remaining (panel A) and field patches (panel B), as ratios to month 0, over the 120 months, with the census ratios as markers at the census dates (month 60 for 1935 and month 120 for 1940). The line is the mean of the 30 seeds and the light band runs from the 10th to the 90th percentile of the seeds. Figure (e) shows each paradigm on its own against the same markers.
""")

code(r"""
OKABE = {"random-utility": "#222222", "satisficing": "#D55E00", "prospect-theory": "#0072B2", "q-learning": "#E69F00",
         "cultural-imitation": "#CC79A7", "consumat": "#009E73", "planned-behavior": "#56B4E9"}
FAMc, FLDc = COL["families left"], COL["field patches"]
traj = {}
for key, col in (("families", FAMc), ("field", FLDc)):
    w = pm.pivot_table(index=["paradigm", "seed"], columns="step", values=col)
    w = w.div(w[0], axis=0)
    for p in PARADIGMS:
        v = w.loc[p].values
        traj[(key, p)] = (v.mean(0), np.percentile(v, 10, axis=0), np.percentile(v, 90, axis=0))
months = np.arange(121)
region_lo, region_hi, region_mean = rec["population 1940/1930, region lowest"], rec["population 1940/1930, region highest"], rec["population 1940/1930, region mean"]

def records(ax, key):
    if key == "families":
        ax.plot([60, 120], [rec["farms 1935/1930"], rec["farms 1940/1930"]], "D", color="black", ms=11, mfc="black", zorder=6, ls="none")
        ax.annotate("farms 1935/1930 = 1.21", (60, rec["farms 1935/1930"]), xytext=(66, rec["farms 1935/1930"] + 0.02), fontsize=8, va="bottom")
        ax.annotate("farms 1940/1930 = 0.85", (120, rec["farms 1940/1930"]), xytext=(98, rec["farms 1940/1930"] - 0.045), fontsize=8, va="top")
        ax.plot([120], [rec["population 1940/1930, Morton"]], "s", color="black", ms=10, zorder=6)
        ax.annotate("Morton population 1940/1930 = 0.53", (120, rec["population 1940/1930, Morton"]), xytext=(116, rec["population 1940/1930, Morton"]), fontsize=8, va="center", ha="right")
        ax.errorbar([123], [region_mean], yerr=[[region_mean - region_lo], [region_hi - region_mean]], fmt="o", color="#555555", ms=9, capsize=5, lw=2, zorder=6)
        ax.annotate("region mean 0.73 (0.63 to 0.81)", (123, region_mean), xytext=(118, region_mean - 0.11), fontsize=8, va="center", ha="right", color="#333333")
    else:
        ax.plot([60, 120], [rec["cropland and fallow 1934/1929"], rec["cropland and fallow 1939/1929"]], "D", color="black", ms=11, zorder=6, ls="none")
        ax.plot([60, 120], [rec["cropland harvested 1934/1929"], rec["cropland harvested 1939/1929"]], "D", color="black", ms=11, mfc="white", mew=2, zorder=6, ls="none")
        ax.annotate("cropland and fallow 1934/1929 = 1.36", (60, 1.36), xytext=(8, 1.62), fontsize=8, arrowprops=dict(arrowstyle="-", color="#777777"))
        ax.annotate("cropland and fallow 1939/1929 = 1.54", (120, 1.54), xytext=(78, 2.0), fontsize=8, arrowprops=dict(arrowstyle="-", color="#777777"))
        ax.annotate("cropland harvested 1934/1929 = 0.54", (60, 0.54), xytext=(66, 0.47), fontsize=8, va="center", ha="left")
        ax.annotate("cropland harvested 1939/1929 = 0.59", (120, 0.59), xytext=(117, 0.66), fontsize=8, va="center", ha="right")

def axes_style(ax, ylab, title):
    ax.set_xlim(0, 135); ax.set_xticks(range(0, 121, 12)); ax.set_xticklabels([str(1930 + i) for i in range(11)], fontsize=8)
    ax.set_ylabel(ylab, fontsize=9); ax.set_title(title, fontsize=10, loc="left"); ax.grid(alpha=0.3)

fig, axs = plt.subplots(2, 1, figsize=(9, 8.6), facecolor="white")
for ax, key, ylab, title in ((axs[0], "families", "families remaining / families at month 0", "A. Families remaining"),
                             (axs[1], "field", "field patches / field patches at month 0", "B. Field patches")):
    ax.set_facecolor("white")
    for p in PARADIGMS:
        m, lo, hi = traj[(key, p)]
        ax.fill_between(months, lo, hi, color=OKABE[p], alpha=0.10, lw=0)
        ax.plot(months, m, color=OKABE[p], lw=2.0, label=p, zorder=3)
    records(ax, key); axes_style(ax, ylab, title)
    if key == "field": ax.set_ylim(0.38, 2.1)
axs[1].set_xlabel("year (month 0 is January 1930, month 120 is December 1939)", fontsize=9)
axs[0].legend(fontsize=8, ncol=2, loc="lower left", frameon=True, framealpha=0.9)
fig.suptitle("Behavior paradigms against the census records (mean of 30 seeds; band: 10th to 90th percentile)", fontsize=10, y=0.995)
fig.tight_layout()
import os
if os.path.isdir("../info"):
    fig.savefig("../info/paradigms-vs-record.png", dpi=100, facecolor="white")
plt.show()
""")

md(r"""
**Figure (d).** Families remaining (A) and field patches (B) as ratios to month 0, by paradigm: the line is the mean of the 30 seeds and the band the 10th to 90th percentile. Black diamonds are the census ratios (filled: farms in A, cropland harvested plus crop failure plus idle or fallow land in B; hollow: cropland harvested alone), the black square is Morton County's population ratio 1940/1930, and the gray point with its bar is the mean and range of the region's seven counties.
""")

code(r"""
fig, axs = plt.subplots(4, 4, figsize=(9, 9.2), sharex=True, facecolor="white")
for g, (key, ylab) in enumerate((("families", "families / at month 0"), ("field", "field patches / at month 0"))):
    for i, p in enumerate(PARADIGMS):
        ax = axs[2 * g + i // 4, i % 4]
        ax.set_facecolor("white")
        for q in PARADIGMS:
            if q != p:
                ax.plot(months, traj[(key, q)][0], color="#bbbbbb", lw=0.7, zorder=1)
        m, lo, hi = traj[(key, p)]
        ax.fill_between(months, lo, hi, color=OKABE[p], alpha=0.18, lw=0); ax.plot(months, m, color=OKABE[p], lw=2.2, zorder=3)
        if key == "families":
            ax.plot([60, 120], [rec["farms 1935/1930"], rec["farms 1940/1930"]], "D", color="black", ms=7, zorder=6, ls="none")
            ax.plot([120], [rec["population 1940/1930, Morton"]], "s", color="black", ms=6, zorder=6)
            ax.errorbar([124], [region_mean], yerr=[[region_mean - region_lo], [region_hi - region_mean]], fmt="o", color="#555555", ms=5, capsize=3, lw=1.5, zorder=6)
            ax.set_ylim(0.45, 1.25)
        else:
            ax.plot([60, 120], [rec["cropland and fallow 1934/1929"], rec["cropland and fallow 1939/1929"]], "D", color="black", ms=7, zorder=6, ls="none")
            ax.plot([60, 120], [rec["cropland harvested 1934/1929"], rec["cropland harvested 1939/1929"]], "D", color="black", ms=7, mfc="white", mew=1.5, zorder=6, ls="none")
            ax.set_ylim(0.4, 2.1)
        ax.set_title(p, fontsize=9, color=OKABE[p] if p != "random-utility" else "black"); ax.grid(alpha=0.3)
        ax.set_xlim(0, 132); ax.set_xticks([0, 60, 120]); ax.set_xticklabels(["1930", "1935", "1940"], fontsize=8)
        if i % 4 == 0: ax.set_ylabel(ylab, fontsize=8)
    ax = axs[2 * g + 1, 3]; ax.axis("off")
    if key == "families":
        ax.text(0, 0.9, "Families remaining\n\nblack diamond: farms\nblack square: Morton population\ngray point and bar: region's counties\nline: mean of 30 seeds\nband: 10th to 90th percentile\ngray lines: the other paradigms", fontsize=8, va="top")
    else:
        ax.text(0, 0.9, "Field patches\n\nfilled diamond: cropland, harvested\nplus failed plus idle or fallow\nhollow diamond: cropland harvested\nline: mean of 30 seeds\nband: 10th to 90th percentile\ngray lines: the other paradigms", fontsize=8, va="top")
fig.tight_layout()
if os.path.isdir("../info"):
    fig.savefig("../info/paradigms-vs-record-each.png", dpi=100, facecolor="white")
plt.show()
""")

md(r"""
**Figure (e).** The same, one paradigm to a panel with the other paradigms' means in gray; the top two rows are families remaining, the bottom two field patches.
""")

code(r"""
# the numbers the Info's comparison with the records states
INFO_R = {  # paradigm: families month 60, families month 120, field month 60, field month 120 (means of 30 seeds)
    "random-utility": ("0.92", "0.85", "1.21", "1.06"), "satisficing": ("0.91", "0.79", "0.96", "1.26"),
    "prospect-theory": ("0.98", "0.96", "1.33", "0.79"), "q-learning": ("0.92", "0.86", "1.14", "1.42"),
    "cultural-imitation": ("0.94", "0.89", "1.17", "1.37"), "consumat": ("0.94", "0.91", "1.44", "1.79"),
    "planned-behavior": ("0.95", "0.92", "1.22", "0.97")}
for p, vals in INFO_R.items():
    for k, v in zip(RECORD, vals):
        check(f"records: {p}, {k} (mean of 30 seeds)", rmean.loc[p, k], v)
for name, v in (("farms 1935/1930", "1.21"), ("farms 1940/1930", "0.85"), ("population 1940/1930, Morton", "0.53"), ("population 1940/1930, region mean", "0.73"),
                ("population 1940/1930, region lowest", "0.63"), ("population 1940/1930, region highest", "0.81"),
                ("cropland and fallow 1934/1929", "1.36"), ("cropland and fallow 1939/1929", "1.54"),
                ("cropland harvested 1934/1929", "0.54"), ("cropland harvested 1939/1929", "0.59")):
    check("records: the record's ratio, " + name, rec[name], v)
check("records: the region is Stanton, Stevens, Grant, Haskell, Seward, Hamilton and Kearny (7 counties)", len(REGION) == 7 and all(c in kpop.index for c in REGION), True, "bool")
check("records: cropland, harvested + failed + idle, 1934 land-use year (acres)", cropland[1935], 221998)
check("records: families never exceed the 79 at the start (the model adds none): largest ratio over all runs", ratio[["families, month 60", "families, month 120"]].max().max() <= 1, True, "bool")
nearest = {k: min(PARADIGMS, key=lambda p: abs(rmean.loc[p, k] - v)) for k, v in RECORD.items()}
print("nearest mean to the record:", nearest)
check("records: families at month 120, the nearest mean to farms 1940/1930 is random-utility", nearest["families, month 120"] == "random-utility", True, "bool")
check("records: field patches at month 60, the nearest mean to cropland and fallow is prospect-theory", nearest["field patches, month 60"] == "prospect-theory", True, "bool")
check("records: field patches at month 120, the nearest mean to cropland and fallow is q-learning", nearest["field patches, month 120"] == "q-learning", True, "bool")
check("records: families at month 60, the nearest mean to farms 1935/1930 is prospect-theory (all below 1)", nearest["families, month 60"] == "prospect-theory", True, "bool")
check("records: families at month 120, the mean of no paradigm is as low as Morton's population ratio", bool((rmean["families, month 120"] > rec["population 1940/1930, Morton"]).all()), True, "bool")
check("records: families at month 120, lowest mean over the paradigms", rmean["families, month 120"].min(), "0.79"); check("records: families at month 120, highest mean over the paradigms", rmean["families, month 120"].max(), "0.96")
""")

md(r"""
**What it shows.** The model's families can only leave, so at month 60 every paradigm lies below 1 where the county's farms rose to 1.21 of 1930; at month 120 the paradigms' families lie between 0.79 and 0.96 of the start, around the farms' 0.85 and above the population's 0.53 for Morton County and 0.73 for the region. The paradigm whose mean is nearest the record is `prospect-theory` for families at month 60 and for field patches at month 60, `random-utility` for families at month 120 and `q-learning` for field patches at month 120 (printed above); none is nearest on every measure. These are comparisons of ratios from a model the paradigms were not calibrated to, at two dates, and they are not evidence that any paradigm describes real families.
""")

md(r"""
## Check against the Info
""")

code(r"""
res = pd.DataFrame(checks, columns=["check", "ours", "Info", "result"])
print(res.result.value_counts().to_string())
res
""")

md(r"""
## Limits

- **The default run's land is not saved.** Section 7b records the default run's families and dust storm days by month, not the land maps behind the Info's ten-years picture; the land maps shipped are those of the conservation run.
- **Garden City evaporation.** The Info's evaporation figures (130 and 183 mm with 0.0162, 13 and 18 mm with 0.00162) need the radiation data of Garden City, which is not shipped; section 6 checks the coefficients' arithmetic only.
- **The wind erosion equation** is shown as a curve for chosen values of the factor $x$; the factors themselves (weather, erodible fraction, crust, roughness, cover) are computed inside the model patch by patch and are not saved.
- **Storm-day fit.** The fit of 654 times the shortfall squared is shown as a curve against Dodge City's record; refitting it needs the stations' rain series of the original paper.
- **The paradigm tournament** compares the paradigms' final state at month 120 under the default settings, for 30 seeds each; it does not say how the paradigms compare under other settings, and the paradigms were not calibrated to Morton County's records. The weather differs slightly between paradigms for the same seed (their choices draw random numbers), so the comparison is paired by seed but not paired exactly in the weather.
- **Soil losses** are the model's, not measurements: no measured 1930s soil loss for Morton County exists to hold them against, as the Info says.

## How to run it

Open the notebook and run the cells from top to bottom. It reads only the files in `data/` (the paradigm runs of section 9 are 7 MB), needs pandas, numpy and matplotlib, uses no network, and takes a few seconds.
""")

nb = nbf.v4.new_notebook()
nb.cells = cells
nb.metadata["kernelspec"] = {"display_name": "Python 3", "language": "python", "name": "python3"}
nb.metadata["language_info"] = {"name": "python"}
nbf.write(nb, OUT)
print("wrote", OUT)
