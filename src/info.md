# Dust Bowl on a real place: Morton County, Kansas

Wheat farm families on the High Plains in the 1930s: drought, dust storms, debt, and the New Deal programs, on a real 12-mile square of Morton County, in the southwest corner of Kansas. The land, its soils, and the farms' numbers come from the records. The wind takes soil from the plowed fields and lays it down downwind, and families that can no longer carry their debt leave.

## What is it?

The 1930s on the Plains are remembered as the Dirty Thirties, the decade of the Dust Bowl. The model asks what the wind took from the plowed land of the High Plains in those years, where it went, and how that -- with drought, wheat prices, debt, and the New Deal programs -- drove families to hold on, plow more, conserve, or leave.

One tick is a month. One patch is a quarter of a quarter section of the Public Land Survey: 40 acres, a quarter of a mile on a side.

<table>
<tr>
<td align="center" valign="top"><img src="file:info/dust-storm-run.gif" width="384" alt="The Morton County window in NetLogo from October 1935 to April 1936: brown clouds of soil blow across the map in each month's dust storms."><br><b>Rendered by NetLogo 7.0.4</b></td>
<td align="center" valign="top"><img src="file:info/dust-storm-run-streaks.gif" width="384" alt="The same run: the wind's streaks show over the fields during the dust storms."><br><b>Rendered by Logos modeling software</b></td>
</tr>
</table>

*The same run twice, October 1935 to April 1936: `random-seed 1935`, every other setting at its default, `show-wind?` on. On the left, rendered by NetLogo 7.0.4 (57 frames; the month and its number of dust storm days are written under each frame; April 1936 has 15), where the dust is drawn as translucent brown clouds that blow across the view while a storm lasts. On the right (44 frames), the wind's streaks show over the fields. The two programs draw the view differently; what the model computes is the same. The NetLogo frames were drawn by a copy of the model with one extra line that saves each frame; nothing in the model's behavior is changed.*

## How to use it

1. Press `setup`. The county's land and soils are read, and 79 farm families (the white houses) claim and plow their first quarter sections.

2. Press `go`. The months run from January 1930; the run stops at December 1939 (`end-with-period?`).

3. Watch the map turn brown in the dry years, and the **Topsoil**, **Land use**, and **Homesteads** plots.

The notes on the Interface say what each group of settings does. The settings are colored by meaning:

<table>
<tr><th style="background-color:#e8e8e8;color:#111111">Setting color</th><th style="background-color:#e8e8e8;color:#111111">What the settings do</th></tr>
<tr><td style="background-color:#cfe0f5;color:#111111">Blue</td><td style="background-color:#cfe0f5;color:#111111">how families behave and decide</td></tr>
<tr><td style="background-color:#f9dcc4;color:#111111">Orange</td><td style="background-color:#f9dcc4;color:#111111">the New Deal programs</td></tr>
<tr><td style="background-color:#cdf0f4;color:#111111">Cyan</td><td style="background-color:#cdf0f4;color:#111111">weather, wind, and soil</td></tr>
<tr><td style="background-color:#e3f5b8;color:#111111">Lime</td><td style="background-color:#e3f5b8;color:#111111">prices and interest</td></tr>
<tr><td style="background-color:#e3e3e6;color:#111111">Gray</td><td style="background-color:#e3e3e6;color:#111111">how the run is shown</td></tr>
</table>

The main settings:

- **`data-period`**: the Dust Bowl decade (1930-39), or a decade without its drought to compare: the 1920s, or 2013-22.

- **`wind-record`**: whose wind blows: Dodge City's record of 1935, the Dust Bowl's own (the default), or of 2017.

- **`storm-wind-factor`**: how hard the wind blows on dust storm days, as a multiple of the month's mean wind. Raise it and more soil blows away.

- **`dust-share`**: the share of the soil the wind lifts that rises as dust and leaves; the rest moves along the ground.

- **`soil-drying-formula`**: how fast the soil dries after rain: by default with the coefficient every printing of the equation gives but one (see "How fast soil dries after rain" below).

- **`how-families-decide`**: how families choose each August: by utility, satisficing, prospect theory, Q-learning, imitation of neighbors, the consumat approach, or planned behavior. Its blue sliders, which tune each way of choosing, sit right below it at the top right of the Interface.

- **The New Deal programs**: `crop-reduction-payments?`, `farm-credit?`, `soil-conservation?`, and `shelterbelts?`, with `policy-years`.

## Things to notice

**The map.** Green is prairie grass. A plowed field shows its soil, dark brown on full topsoil and pale where it has blown away, under wheat that greens over the winter and turns gold by July. In a month of dust storms an amber haze lies over everything.

**When a family leaves.** Its house comes off the map. Its plowed fields are left untended: they turn **dark gray**, bare soil that nobody tends, and the patch where the house stood turns **near black**. The monitors count `homesteads` still farming and the `families left`.

![The map at the start and at the end of one run: 79 white houses at month 0; at month 120 the houses of the families that left are gone, their land dark gray and their house sites near black. Random-seed 1935, every other setting at its default. Rendered by NetLogo 7.0.4.](file:info/families-leave.png)

*Month 0 (left) and month 120 (right) of one run, in NetLogo's own view.*

<!--jump: What is it? | #WHAT IS IT?-->
<!--jump: How to use it | #HOW TO USE IT-->
<!--jump: Things to notice | #THINGS TO NOTICE-->
<!--jump: What was found | #WHAT WAS FOUND-->
<!--jump: Things to try | #THINGS TO TRY-->
<!--jump: Pictures | #PICTURES-->
<!--jump: What is real | #WHAT IS REAL-->
<!--jump: Assumptions | #ASSUMPTIONS-->
<!--jump: How the wind takes and lays down soil | #HOW THE WIND TAKES AND LAYS DOWN SOIL-->
<!--jump: How fast soil dries after rain | #HOW FAST SOIL DRIES AFTER RAIN-->
<!--jump: Things to know | #THINGS TO KNOW-->
<!--jump: How the families, the money and the programs work | #HOW THE FAMILIES, THE MONEY AND THE PROGRAMS WORK-->
<!--jump: Background | #BACKGROUND-->
<!--jump: One month, step by step | #ONE MONTH, STEP BY STEP-->
<!--jump: The New Deal programs | #THE NEW DEAL PROGRAMS-->
<!--jump: Morton County background | #MORTON COUNTY BACKGROUND-->
<!--jump: The place | #THE PLACE-->
<!--jump: Settlement and the wheat boom | #SETTLEMENT AND THE WHEAT BOOM-->
<!--jump: The drought and the storms, 1931 to 1939 | #THE DROUGHT AND THE STORMS, 1931 TO 1939-->
<!--jump: Elkhart and Rolla | #ELKHART AND ROLLA-->
<!--jump: Population loss | #POPULATION LOSS-->
<!--jump: The federal response | #THE FEDERAL RESPONSE-->
<!--jump: The Cimarron National Grassland | #THE CIMARRON NATIONAL GRASSLAND-->
<!--jump: Recovery since | #RECOVERY SINCE-->
<!--jump: What the model leaves out | #WHAT THE MODEL LEAVES OUT-->
<!--jump: How to cite | #HOW TO CITE-->
<!--jump: Credits and references | #CREDITS AND REFERENCES-->
<!--jump: Copyright and license | #COPYRIGHT AND LICENSE-->

**Settings.** `random-seed 1935`; every setting at its default (`wind-record` "Dodge City 1935", `soil-drying-formula` "ten times faster (0.0162)", `end-with-period?` on); `show-wind?` off, since it only draws.

**What the colors mean.**

<table>
<tr><th style="background-color:#e8e8e8;color:#111111">On the map</th><th style="background-color:#e8e8e8;color:#111111">Means</th></tr>
<tr><td style="background-color:#f4f4f4;color:#111111">White house</td><td style="background-color:#f4f4f4;color:#111111">A family still farming</td></tr>
<tr><td style="background-color:#c9dfb4;color:#111111">Green</td><td style="background-color:#c9dfb4;color:#111111">Prairie grass</td></tr>
<tr><td style="background-color:#f0d9a0;color:#111111">Brown, gold</td><td style="background-color:#f0d9a0;color:#111111">A plowed field: its soil, under wheat</td></tr>
<tr><td style="background-color:#56565e;color:#ffffff">Dark gray</td><td style="background-color:#56565e;color:#ffffff">Abandoned land: the fields a family left</td></tr>
<tr><td style="background-color:#1c1a1a;color:#ffffff">Near black</td><td style="background-color:#1c1a1a;color:#ffffff">Where a family that left had its house</td></tr>
</table>

December 1939 had dust storms; their amber haze is left off the month-120 picture so that the colors read as this key gives them.

**The wind.** The arrow in the corner shows the wind.

**The plots.** **Dust storm days** sets the model's storm days beside Dodge City's record, and **Wheat yield** its harvests beside Kansas's. **August choices** shows what the families chose each year.

## What was found

In the run above, nine families left: three in 1934, one in 1935, three in 1937, and two in 1938. Their houses are gone from the month-120 map.

With soil conservation and shelterbelts on, the same seed leaves 70 of the 79 families farming at month 120, as it does with them off (see Pictures).

Across the seven behavior paradigms, run with 30 matched seeds each, the mean number of families that left by month 120 runs from 2.9 (`prospect-theory`) to 16.2 (`satisficing`), with 11.5 for the default (see Comparing paradigms).

## Things to try

- Run the 1930s, then set `data-period` to "1920-29 (control)" and run again. How many families leave, and how much soil blows?

- Turn on `soil-conservation?` and `shelterbelts?`, run the 1930s again with the same seed, and compare the **Topsoil** plot.

- Set `storm-wind-factor` to 1.5, then to 2.5. Nothing in the record says how hard the storms blew; this is the setting that moves the result most.

- Change `how-families-decide` and see whether families who learn from their own harvests leave sooner than families who copy their neighbors.

- Run the experiment "Homesteads paradigm tournament" in BehaviorSpace, or set `how-families-decide` to each paradigm in turn with the same `random-seed`, and compare the **Homesteads** plot with the table in Comparing paradigms.

## Pictures

![The Morton County window over ten years: six frames, month 0 to month 120, from a run of this model. Native grass is green, plowed wheat gold, fields going back to grass pale green, abandoned bare soil dark gray, and the patches where a family that left had its house near black.](file:info/ten-years.gif)

*Ten model years, drawn with matplotlib from the land grids of one run of this model in NetLogo 7.0.4, headless: `random-seed 1935`, every setting at its default (`wind-record` "Dodge City 1935", `soil-drying-formula` "ten times faster (0.0162)", `end-with-period?` on), `show-wind?` off (it only draws), `soil-conservation?` and `shelterbelts?` off, 120 months. Each frame is the land use at that month (0, 24, 48, 72, 96, and 120), in the classes of the 3D view; the hills are shaded from the USGS elevation.*

![Two maps of the window at month 120 side by side: this run with the model's default settings, and a run with soil conservation and shelterbelts on. The legend is the same as above. Drawn with matplotlib from the land grids of two runs in NetLogo 7.0.4.](file:info/without-and-with-conservation.png)

*Month 120 of two NetLogo runs, both `random-seed 1935`, every setting at its default (`wind-record` "Dodge City 1935", `soil-drying-formula` "ten times faster (0.0162)", `end-with-period?` on), `show-wind?` off (it only draws). Left: `soil-conservation?` and `shelterbelts?` off (the run above). Right: the same with both on. The two differ in those two switches only. In both runs 70 of the 79 families are still farming at the end.*

![The same land at month 120 drawn as a tilted surface with the elevation exaggerated, colored by land use. Drawn with matplotlib (not the 3D view) from the land grid of the same run: random-seed 1935, every other setting at its default, NetLogo 7.0.4.](file:info/tilt-3d.png)

*The month-120 land of the run above (switches off), tilted with the relief exaggerated.*

**The land in three dimensions**

![The land at month 0 (January 1930), month 60 (December 1934) and month 120 (December 1939): random-seed 1935, every other setting at its default, 3D view colored by land use.](file:info/dust-bowl-3d-over-time.png)

*Rendered by Logos modeling software*

![The month-120 land of that run seen from three sides by turning the 3D view: random-seed 1935, every other setting at its default.](file:info/dust-bowl-3d-angles.png)

*Rendered by Logos modeling software*

![A month with dust storms (December 1934, 8 days; the amber haze is on) beside a month without (August 1931): random-seed 1935, every other setting at its default.](file:info/dust-bowl-3d-storm-haze.png)

*Rendered by Logos modeling software*

## What is real

- **The land.** A 12-mile square of Morton County: townships 32 and 33 south, ranges 41 and 42 west of the sixth principal meridian, north of the Cimarron River around Richfield. A section is 4 by 4 patches and a quarter section 2 by 2. The survey is not quite square, so the patches are 38.6 to 40.5 real acres (`data/morton-plss.csv` names each patch's township, range, section, and quarter).

- **Elevation**, from the U.S. Geological Survey's 3D Elevation Program: 998 to 1,089 m.

- **The soils**, from the Natural Resources Conservation Service's soil survey: for each patch the main soil at its middle, with its wind erodibility group and index, its land capability class, and the texture, organic matter, carbonate, depth, and density of its surface horizon and of the horizon below. The commonest are Wagonbed, Richfield, Atchison, and Ulysses.

- **The county's farms**, from the Censuses of Agriculture of 1930, 1935 and 1940: 393 farms in 1930, 475 in 1935, and 334 in 1940; land and buildings worth $21.85 an acre in 1930 and $8.10 in 1940; in 1934 more cropland failed (99,936 acres) than was harvested (75,877).

- **The days with rain** in each month at Elkhart, the weather station in the county, 1900 to 1939.

Each file in `data/` has a `.dictionary.toml` beside it with its source, the day it was fetched, and its license. All of it is the work of U.S. government agencies and in the public domain.

## Assumptions

What the records do not give, the model fills in:

- **The farms.** Who owned which quarter section in 1930 is not public data, so the families are drawn to fit the census: as many as the window's share of the county's farms (79), each with the county's average cropland (3 quarter sections), sited at random on land the soil survey rates fit for crops. **No family, farm or owner in this model is a real one.**

- **The wind.** No wind speeds were recorded in Morton County in the 1930s. The wind here is Dodge City's, about 180 km to the northeast: each calendar month's mean speed, the spread of its speeds, and the directions of its strong winds. `wind-record` picks the record of 1935 (the default; about four observations a day, so its counts of strong winds are small) or of 2017 (one an hour). *This wind was recorded at Dodge City. It shows what the wind did there, not what it did here.* Dodge City's spring of 1935 was windier than its spring of 2017: April's mean wind was 7.9 m/s against 6.8.

- **The dust storm days**: a year's count follows the rain of the three years before (Chepil, Siddoway and Armbrust 1963, fitted to Dodge City's record). What a storm day does to the land is worked out on the patches.

## How the wind takes and lays down soil

The wind's work is the **Revised Wind Erosion Equation** (RWEQ: Fryrear and others 1998; equations as in Fryrear, Chen and Lester 2001), written from the papers.

For each patch RWEQ gives the most soil the wind can carry over it and how quickly the wind fills, from the month's wind, rain, and warmth, and from the patch's soil (its erodible fraction and crust, from texture), its cover (grass and wheat protect it), its ridges (listing) and its shelter (shelterbelts).

In symbols, for one patch and a period of at most 15 days. The most soil the wind can carry over a meter of width comes from the product of five factors:

![latex: x = \mathrm{WF}\cdot \mathrm{EF}\cdot \mathrm{SCF}\cdot K^{\prime}\cdot \mathrm{COG}](file:info/eq-rweq-x.png)

Here WF is the weather factor (wind, air density, soil wetness, snow cover), EF the erodible fraction of the soil, SCF its crust factor, K′ its roughness (ridges), and COG the crop and cover factor. Then:

![latex: Q_{\max} = 109.8\\,x, \qquad s = 150.71\\,x^{-0.3711}](file:info/eq-rweq-qmax.png)

Here Qmax is the most soil the wind can carry, in kg per meter of width, and `s` is the critical field length in meters. Over uniform ground, the soil carried a distance `d` downwind of the field's edge is:

![latex: Q(d) = Q_{\max}\left(1 - e^{-(d/s)^{2}}\right)](file:info/eq-rweq-q.png)

The model then carries the soil from patch to patch along the wind. Over bare ground the wind picks soil up until it is full; where it reaches grass, wheat, or shelter it can carry less and lays the rest down. So a plowed field loses soil and the grass downwind of it gains it, and a field that gains soil has its wheat buried (`drift`). Carrying the soil from patch to patch is this model's own extension of RWEQ, which is published for one field of uniform ground.

- Each month the ordinary wind blows on the days without a dust storm, with the month's spread of speeds and directions.

- On dust storm days the wind is `storm-wind-factor` times the month's mean, from one direction drawn from the month's wind rose.

- A share of what the wind lifts (`dust-share`, an assumption) goes into the air as dust: the dust clouds. The rest moves along the ground.

- `topsoil` is the share of the surface horizon that is left, from 0 to 1. A topsoil of 1 weighs the horizon's depth times its density: 110 to 500 kg for each square meter, about 220 on average (surface horizons here are 13 to 20 cm thick on 92% of the patches, and 7 to 33 cm overall). As it wears away, the soil at the surface becomes more like the horizon below. Where soil is laid down, `topsoil` can pass 1.

- Every kilogram is accounted for: what the wind took is laid down on another patch, carried out of the area, or lifted as dust (`wind-account`, and the reporter `wind-balance`, which stays at zero but for rounding).

Worn soil blows more because its subsoil comes up, and abandoned fields blow because they are bare.

## How fast soil dries after rain

RWEQ sets how wet the soil is by how much of a period's rain the sun can evaporate again (its equations 4 and 5). Fryrear, Chen and Lester (2001), the paper this model takes its equations from, print the coefficient of that evaporation as 0.00162. The model uses 0.0162 by default, ten times more, so soil dries ten times faster after rain; `soil-drying-formula` "as printed (0.00162)" is the other choice.

- **Every other printing, and the original, gives 0.0162.** Jarrah, Mayel, Tatarko, Funk and Kuka (2020), a review of wind erosion models with an author from the USDA's wind erosion unit, and the RWEQ studies since print the same equation with 0.0162. None but the 2001 paper prints 0.00162.

- **The physics gives about 0.0162.** The equation has the form of Hargreaves's radiation formula, whose coefficient is 0.0135: 0.0162 is that times 1.2, and 0.00162 is a tenth of it.

- **The check against the weather here agrees.** At Garden City, Kansas, the equation evaporates 130 mm in April and 183 mm in May with 0.0162, and 13 and 18 mm with 0.00162. A pan of water there loses 208 and 268 mm in those months, and land loses roughly half to most of what a pan does.

- **The original prints 0.0162.** Samani and Pessarakli (1986), the paper the equation is credited to, give it as `ET = 0.0162 Rg (TC + 17.8)` (their equation 2, which they take from Hansen and others 1979), for an alfalfa reference crop, with the radiation in mm of evaporation a day and the temperature in degrees C. They call 0.0162 a calibration coefficient based on lysimeter data from Davis, California. The paper tests the method at Mesa, Arizona, against seven years of measured alfalfa water use, not in Kansas, and does not print 0.0135. That 0.0162 is 1.2 times Hargreaves's 0.0135 for grass is this Info's own observation, not the paper's.

The sources are cited above (see references); the full evidence is in the model's ODD description (Soil drying).

## Things to know

- **The storm days' wind is counted twice over, a little.** The month's ordinary wind takes its speeds from all the month's hours, the strongest among them; the storm days then blow a steady strong wind besides.

- **Listing ridges** are laid across the wind that does the damage by the wind data (north and south). Against a wind from another heading they protect less than half.

- **`debt-tolerance`**: the debt load, against the value of a family's land, at which half of the families would leave in a year (see Leaving below). Land here is valued at what the census says ($21.85 an acre), so a given debt weighs less than on cheaper land, and there are 79 farms.

- **The AAA's allotment** takes whole quarter sections out of wheat, so up to three patches more than the limit asks.

- **The numbers are not calibrated.** RWEQ was fitted to fields in the 1990s; how much soil a 1930s storm took from Morton County's fields is not known well enough to check it against. The model's README says what was compared and what came out.

# How the families, the money and the programs work

This part describes the families, the money and the programs. Where this part and the part above differ, the part above rules: it says what the real place changes.

## Background

Most homesteaders of the time farmed under the belief that "rain follows the plow". A drought in the 1890s was followed by a wet period into the 1920s; then drought hit the region in the 1930s.

- **Wheat farms** spread over the grassland in "the great plow-up".

- **Rain** fell 15 to 25% short of normal and stayed below average for almost a decade, and varied from year to year.

- **Dust storms** eroded the soil and covered everything; farm animals suffocated, and people died of "dust pneumonia". In 1934 one storm carried dust as far as New York and Washington, DC, 2,000 miles away.

- **Wheat prices** doubled during the First World War and fell afterward, from about $1.00 a bushel in 1930 to $0.25 in 1931.

- **Debts** grew, and as people moved away the banks left the land unmanaged.

Regular rain returned by the end of 1939. For more, see Ken Burns's documentary *The Dust Bowl* (PBS, 2012).

## One month, step by step

![One month, step by step: the model's go procedure drawn as a flowchart from its code. Settings: model defaults (the flowchart is the same for any seed).](file:info/dust-bowl-one-month-flowchart.png)

*Rendered by Logos modeling software*

### Setup

The first wave of homesteaders: each claims land and plows it, `initial-farm-size` quarter sections (3 here, 480 acres, as wheat farms had grown to by 1930 in the plow-up of the 1920s), with a mortgage of $800 a quarter. Prairie is green.

### Data

The model reads its data at setup from the files in `dustbowl-data`, by their paths relative to the model, with NetLogo's own `csv` extension. Setup keeps what it read and reads the files again only when `data-period` changes. Each file's citation and retrieval date are in its `.dictionary.toml`.

<table style="border-collapse:collapse;background:#1e2128;color:#f0f0f0;">
<tr><th style="background:#2b2f3a;color:#f0f0f0;padding:4px 8px;border:1px solid #666;text-align:left;">File</th><th style="background:#2b2f3a;color:#f0f0f0;padding:4px 8px;border:1px solid #666;text-align:left;">What it holds</th><th style="background:#2b2f3a;color:#f0f0f0;padding:4px 8px;border:1px solid #666;text-align:left;">Source</th></tr>
<tr><td style="background:#1e2128;color:#f0f0f0;padding:4px 8px;border:1px solid #666;vertical-align:top;"><code>dust_bowl_weather_daily_1930s.csv</code></td><td style="background:#1e2128;color:#f0f0f0;padding:4px 8px;border:1px solid #666;vertical-align:top;">Daily rain and maximum temperature, 1930-1939, at Dodge City, Ashland, Cimarron, and Hugoton</td><td style="background:#1e2128;color:#f0f0f0;padding:4px 8px;border:1px solid #666;vertical-align:top;">NOAA GHCN-Daily, retrieved 2026-10-27</td></tr>
<tr><td style="background:#1e2128;color:#f0f0f0;padding:4px 8px;border:1px solid #666;vertical-align:top;"><code>ghcnd_baseline_1900_1929.csv</code></td><td style="background:#1e2128;color:#f0f0f0;padding:4px 8px;border:1px solid #666;vertical-align:top;">The same stations, 1900-1929: the normal rain and heat of each month before the drought, and the 1920s</td><td style="background:#1e2128;color:#f0f0f0;padding:4px 8px;border:1px solid #666;vertical-align:top;">NOAA GHCN-Daily, retrieved 2026-10-28</td></tr>
<tr><td style="background:#1e2128;color:#f0f0f0;padding:4px 8px;border:1px solid #666;vertical-align:top;"><code>ghcnd_recent_2013_2022.csv</code></td><td style="background:#1e2128;color:#f0f0f0;padding:4px 8px;border:1px solid #666;vertical-align:top;">The same stations, 2013-2022, with Dodge City's wind speeds</td><td style="background:#1e2128;color:#f0f0f0;padding:4px 8px;border:1px solid #666;vertical-align:top;">NOAA GHCN-Daily, retrieved 2026-10-28</td></tr>
<tr><td style="background:#1e2128;color:#f0f0f0;padding:4px 8px;border:1px solid #666;vertical-align:top;"><code>&lt;file&gt;.station-months.csv and &lt;file&gt;.months.csv</code></td><td style="background:#1e2128;color:#f0f0f0;padding:4px 8px;border:1px solid #666;vertical-align:top;">Two monthly files beside each daily weather file: each station's rain in each month, and the stations' mean maximum temperature (and wind where recorded)</td><td style="background:#1e2128;color:#f0f0f0;padding:4px 8px;border:1px solid #666;vertical-align:top;">Each one's dictionary cites its daily file and says how it was summed</td></tr>
<tr><td style="background:#1e2128;color:#f0f0f0;padding:4px 8px;border:1px solid #666;vertical-align:top;"><code>kansas_wheat_history_1866_2023.csv</code></td><td style="background:#1e2128;color:#f0f0f0;padding:4px 8px;border:1px solid #666;vertical-align:top;">Kansas's acres planted and harvested, yield, and price received each crop year</td><td style="background:#1e2128;color:#f0f0f0;padding:4px 8px;border:1px solid #666;vertical-align:top;">USDA NASS Kansas Field Office, <i>Kansas Wheat History</i>, 2023</td></tr>
<tr><td style="background:#1e2128;color:#f0f0f0;padding:4px 8px;border:1px solid #666;vertical-align:top;"><code>dodge_city_dust_storms_1924_1961.csv</code></td><td style="background:#1e2128;color:#f0f0f0;padding:4px 8px;border:1px solid #666;vertical-align:top;">Dust storm days at Dodge City each year</td><td style="background:#1e2128;color:#f0f0f0;padding:4px 8px;border:1px solid #666;vertical-align:top;">Chepil, Siddoway and Armbrust 1963, Table 1</td></tr>
<tr><td style="background:#1e2128;color:#f0f0f0;padding:4px 8px;border:1px solid #666;vertical-align:top;"><code>fred_cpiaucns_1913_2026.csv</code></td><td style="background:#1e2128;color:#f0f0f0;padding:4px 8px;border:1px solid #666;vertical-align:top;">The Consumer Price Index, to deflate modern prices</td><td style="background:#1e2128;color:#f0f0f0;padding:4px 8px;border:1px solid #666;vertical-align:top;">BLS, via FRED</td></tr>
<tr><td style="background:#1e2128;color:#f0f0f0;padding:4px 8px;border:1px solid #666;vertical-align:top;"><code>census_county_population_kansas_1900_1990.csv</code></td><td style="background:#1e2128;color:#f0f0f0;padding:4px 8px;border:1px solid #666;vertical-align:top;">Every Kansas county's population at each census, to compare with the families that stay</td><td style="background:#1e2128;color:#f0f0f0;padding:4px 8px;border:1px solid #666;vertical-align:top;">U.S. Census Bureau</td></tr>
<tr><td style="background:#1e2128;color:#f0f0f0;padding:4px 8px;border:1px solid #666;vertical-align:top;"><code>farm_mortgage_interest_rates.csv</code></td><td style="background:#1e2128;color:#f0f0f0;padding:4px 8px;border:1px solid #666;vertical-align:top;">The average interest rate on farm mortgages each year, and the Federal Land Banks' from 1933</td><td style="background:#1e2128;color:#f0f0f0;padding:4px 8px;border:1px solid #666;vertical-align:top;">Federal Reserve FEDS 2013-33; Federal Reserve Bank of Kansas City, Agricultural Credit Survey (Kansas, 2013-22); earlier years from three documented averages, interpolated; the file's dictionary gives each year's basis</td></tr>
</table>

### The decade

`data-period` picks the decade whose recorded weather drives the model: the Dust Bowl, "1930-39 (Dust Bowl)", or a control, "1920-29 (control)" (the decade before, from the 1900-1929 file) or "2013-22 (control)" (the latest complete decade). The years shown follow it.

### Weather

With `rain-source` at "recorded (data)" (the default), each month's rain is the period's recorded rain (the mean of the stations' monthly totals) and its heat the recorded mean daily maximum temperature. With "normal with drought (sliders)", and after the period, each month gets its 1900-1929 normal rain, reduced by `drought-severity` and varied at random by `rain-variability`, and its normal heat.

With `wind-source` at "recorded (data)" (the default), each month's windiness is its measured mean wind speed against the year's mean: the month itself in the 2013-22 period, and otherwise Dodge City's 2013-2022 mean for that calendar month, since no wind speeds were recorded here before. With "seasonal sliders", `storm-chance-winter`, `storm-chance-spring`, `storm-chance-summer`, and `storm-chance-fall` set each season's windiness instead. The windiness spreads the year's dust storm days over its months and scales the month's wind.

### Wheat

Winter wheat is sown in September, greens over the winter, ripens to amber by June, and is harvested in July. A field's harvest follows its topsoil and its spring (March to June) moisture, and a field buried by drifting soil gives less.

### Money

The crop sells at Kansas's price received for its crop year (the Kansas marketing season begins in June), or at `fixed-wheat-price` with `price-source` at "slider". `control-prices` picks whose prices: "the period's own", or the 1930s' or the 1920s' for the same year of the decade.

Prices after 1941 are deflated to 1930 dollars with the Consumer Price Index, since the model's costs are those of around 1930. Modern yields and costs are not modeled, so modern prices alone leave 1930s farms far short.

The crop pays the year's costs (each acre farmed, the family's living, interest on debt), and the rest pays down debt. Interest, with `interest-source` at "recorded (data)" (the default), is the year's average farm mortgage rate: 6.1% to 6.4% in the 1920s, falling from 6.1% in 1933 to 5.4% in 1939 (the private lenders' average), and Kansas's own 4.5% to 5.8% in 2013-22; or `interest-rate` with "slider". The rates are of their own time, not deflated, so in the 2013-22 control they are charged on debts in 1930 dollars, an approximation.

### Plowing more, or less

Every August each family chooses:

- **expand**: borrow to plow another quarter section within `farm-radius` patches of its house;

- **hold**: keep its fields;

- **retire**: let its most worn quarter section go back to grass;

- **conserve**: once the Soil Conservation Service offers it, keep its fields and list them against the wind.

Its behavior paradigm (`how-families-decide`) makes the choice: from the options' utilities (next year's income counted up to the family's target, less `debt-aversion` times its debt against its land), by learning from what its choices earned, or by copying neighbors. Cheap wheat leaves families short of their target, so more land is worth more to them. A house's size shows how much land it plows.

### Leaving

After the harvest, the chance that a family leaves rises with its debt against the value of its land: half would leave in a year at a debt load of `debt-tolerance`. When a family leaves, its house comes off the map, its plowed fields are left untended (bare, with no grass coming back: dark gray on the map), and the patch where its house stood is drawn near black. A field it had already retired goes on going back to grass. No new family takes its place.

### Soil

The wind's work is described above. Grass rebuilds topsoil slowly where nobody plows (`grass-rebuild-rate`, a percent of the missing topsoil a year).

### Dust storms

Counted in days, as the Weather Bureau did. Chepil, Siddoway and Armbrust (1963) found that a year's dust storms at Dodge City follow the climate of the three years before. Fitted to their counts against the stations' rain, a year's dust storm days are about 654 times the square of the last 36 months' rain shortfall (1 less their rain as a share of normal): near none in a normal decade, about 70 a year a third below normal. The days are spread over the months by windiness cubed, as wind erosion grows with the cube of the wind's speed. `dust-storm-intensity` scales the days: 50 is the fitted level.

In a month with dust storms, the storm days run together as one storm. The wind blows from a direction drawn from the month's wind rose (or from `wind-from`, in degrees, 0 from the north, with `wind-source` at "seasonal sliders"), give or take 20 degrees, shown by the vane in the view's corner. Patches send what the storm lifts up as dust clouds, which blow downwind a patch at a time, dropping part of their soil at each step, most where grass or wheat slows the wind.

Soil that settles on a field buries the wheat (sandy on the map) until it is plowed in after the harvest. Dust blown past the edge, or still in the air at the end of the day, is carried off (a monitor counts it).

With `show-wind?` on, the view is redrawn at each step of the wind so the dust can be watched; it slows the model, and BehaviorSpace runs ignore it. Each patch's `wind-x` and `wind-y` hold the storm's wind there, for drawing it; they change nothing in the model's results.

### Checking against the record

The **Dust storm days** plot shows Dodge City's recorded days beside the model's (1924-1961), and the **Wheat yield** plot Kansas's recorded yield beside the model's. Kansas's yields are statewide, the wetter east included, so the southwest's were lower. The **Homesteads** plot shows Morton County's population at the censuses at the start and end of the period, scaled to the families at the start; population counts every resident, not only farm families.

### Comparing paradigms

The experiment "Homesteads paradigm tournament" runs each of the seven behavior paradigms of `how-families-decide` for 120 months, with every other setting at its default. Each paradigm gets the same 30 random seeds (1001 to 1030), so the 30 runs of one paradigm can be set beside the 30 of another, seed by seed. The table gives the mean of those 30 runs at month 120 (the notebook in `analysis/` has the standard deviations and the paired differences).

<table>
<tr><th style="background-color:#e8e8e8;color:#111111">Paradigm</th><th style="background-color:#e8e8e8;color:#111111">Families left at month 120</th><th style="background-color:#e8e8e8;color:#111111">Families that left</th><th style="background-color:#e8e8e8;color:#111111">Field patches</th><th style="background-color:#e8e8e8;color:#111111">Retired patches</th><th style="background-color:#e8e8e8;color:#111111">Abandoned patches</th><th style="background-color:#e8e8e8;color:#111111">Mean debt of the families left</th></tr>
<tr><td style="background-color:#cfe0f5;color:#111111">random-utility (default)</td><td style="background-color:#cfe0f5;color:#111111;text-align:right">67.5</td><td style="background-color:#cfe0f5;color:#111111;text-align:right">11.5</td><td style="background-color:#cfe0f5;color:#111111;text-align:right">1008.9</td><td style="background-color:#cfe0f5;color:#111111;text-align:right">334.1</td><td style="background-color:#cfe0f5;color:#111111;text-align:right">154.3</td><td style="background-color:#cfe0f5;color:#111111;text-align:right">1,791</td></tr>
<tr><td style="background-color:#f2f2f2;color:#111111">satisficing</td><td style="background-color:#f2f2f2;color:#111111;text-align:right">62.8</td><td style="background-color:#f2f2f2;color:#111111;text-align:right">16.2</td><td style="background-color:#f2f2f2;color:#111111;text-align:right">1194.8</td><td style="background-color:#f2f2f2;color:#111111;text-align:right">254.7</td><td style="background-color:#f2f2f2;color:#111111;text-align:right">155.1</td><td style="background-color:#f2f2f2;color:#111111;text-align:right">2,467</td></tr>
<tr><td style="background-color:#ffffff;color:#111111">prospect-theory</td><td style="background-color:#ffffff;color:#111111;text-align:right">76.1</td><td style="background-color:#ffffff;color:#111111;text-align:right">2.9</td><td style="background-color:#ffffff;color:#111111;text-align:right">748.5</td><td style="background-color:#ffffff;color:#111111;text-align:right">499.1</td><td style="background-color:#ffffff;color:#111111;text-align:right">42.4</td><td style="background-color:#ffffff;color:#111111;text-align:right">232</td></tr>
<tr><td style="background-color:#f2f2f2;color:#111111">q-learning</td><td style="background-color:#f2f2f2;color:#111111;text-align:right">68.2</td><td style="background-color:#f2f2f2;color:#111111;text-align:right">10.8</td><td style="background-color:#f2f2f2;color:#111111;text-align:right">1348.3</td><td style="background-color:#f2f2f2;color:#111111;text-align:right">149.1</td><td style="background-color:#f2f2f2;color:#111111;text-align:right">121.7</td><td style="background-color:#f2f2f2;color:#111111;text-align:right">1,450</td></tr>
<tr><td style="background-color:#ffffff;color:#111111">cultural-imitation</td><td style="background-color:#ffffff;color:#111111;text-align:right">70.3</td><td style="background-color:#ffffff;color:#111111;text-align:right">8.7</td><td style="background-color:#ffffff;color:#111111;text-align:right">1298.0</td><td style="background-color:#ffffff;color:#111111;text-align:right">150.5</td><td style="background-color:#ffffff;color:#111111;text-align:right">102.4</td><td style="background-color:#ffffff;color:#111111;text-align:right">799</td></tr>
<tr><td style="background-color:#f2f2f2;color:#111111">consumat</td><td style="background-color:#f2f2f2;color:#111111;text-align:right">72.2</td><td style="background-color:#f2f2f2;color:#111111;text-align:right">6.8</td><td style="background-color:#f2f2f2;color:#111111;text-align:right">1698.9</td><td style="background-color:#f2f2f2;color:#111111;text-align:right">8.8</td><td style="background-color:#f2f2f2;color:#111111;text-align:right">126.3</td><td style="background-color:#f2f2f2;color:#111111;text-align:right">850</td></tr>
<tr><td style="background-color:#ffffff;color:#111111">planned-behavior</td><td style="background-color:#ffffff;color:#111111;text-align:right">72.4</td><td style="background-color:#ffffff;color:#111111;text-align:right">6.6</td><td style="background-color:#ffffff;color:#111111;text-align:right">916.7</td><td style="background-color:#ffffff;color:#111111;text-align:right">340.8</td><td style="background-color:#ffffff;color:#111111;text-align:right">76.8</td><td style="background-color:#ffffff;color:#111111;text-align:right">401</td></tr>
</table>

Counts are patches, except the first two columns (families); the debt is the mean debt of the families still farming, in dollars. The default paradigm is `random-utility`.

Reading the table: `prospect-theory` had the fewest departures (2.9) and the least debt ($232), and `satisficing` the most (16.2) and the most debt ($2,467); the default had 11.5. Taking each paradigm's difference from the default seed by seed, the 95 percent interval for departures excludes zero for every paradigm but `q-learning` (`prospect-theory` was 8.7 below the default, interval 7.3 to 10.0 below; `satisficing` 4.7 above, interval 3.0 to 6.3), and the interval for debt excludes zero for all six. Within a paradigm the seeds spread by a few families (a standard deviation of 1.8 to 3.5 in departures), smaller than the 13.3 between the lowest and the highest paradigm, but not smaller than every gap between neighbors.

The weather is nearly the same in every paradigm (the mean dust storm days at month 120 run from 462 to 475, the mean topsoil from 0.976 to 0.981), but not identical: a family's choice draws random numbers, so the same seed gives slightly different weather in different paradigms.

**Against the county's records.** The census gives Morton County's farms and cropland at 1930, 1935, and 1940, and its population at 1930 and 1940. Month 0 of a run is January 1930, month 60 is December 1934 (set against the 1935 census, whose land use is that of 1934), and month 120 is December 1939 (set against 1940). As the **Homesteads** plot does, the comparison is in ratios to the start, not in counts: the families remaining over the 79 at the start against the county's farms over those of 1930, and the field patches (the plowed patches) over those at the start against the county's cropland. Cropland here is cropland harvested, crop failure, and idle or fallow land added, because a plowed patch is plowed whether or not a crop is harvested from it; cropland harvested alone fell to 0.54 of the 1929 figure in 1934 and 0.59 in 1939. The region is the Kansas counties in the file around Morton: Stanton and Stevens, which border it, and Grant, Haskell, Seward, Hamilton, and Kearny; its ratio is the mean of the seven counties' ratios, with their range. The table gives the mean of each paradigm's 30 runs.

<table>
<tr><th style="background-color:#e8e8e8;color:#111111"></th><th style="background-color:#e8e8e8;color:#111111">Families, month 60 (1935)</th><th style="background-color:#e8e8e8;color:#111111">Families, month 120 (1940)</th><th style="background-color:#e8e8e8;color:#111111">Field patches, month 60</th><th style="background-color:#e8e8e8;color:#111111">Field patches, month 120</th></tr>
<tr><td style="background-color:#f9dcc4;color:#111111">The record: farms; cropland and fallow</td><td style="background-color:#f9dcc4;color:#111111;text-align:right">1.21</td><td style="background-color:#f9dcc4;color:#111111;text-align:right">0.85</td><td style="background-color:#f9dcc4;color:#111111;text-align:right">1.36</td><td style="background-color:#f9dcc4;color:#111111;text-align:right">1.54</td></tr>
<tr><td style="background-color:#f9dcc4;color:#111111">The record: population 1940 over 1930</td><td style="background-color:#f9dcc4;color:#111111;text-align:right">none</td><td style="background-color:#f9dcc4;color:#111111;text-align:right">0.53 Morton; 0.73 region (0.63 to 0.81)</td><td style="background-color:#f9dcc4;color:#111111;text-align:right">none</td><td style="background-color:#f9dcc4;color:#111111;text-align:right">none</td></tr>
<tr><td style="background-color:#ffffff;color:#111111">random-utility</td><td style="background-color:#ffffff;color:#111111;text-align:right">0.92</td><td style="background-color:#ffffff;color:#111111;text-align:right">0.85</td><td style="background-color:#ffffff;color:#111111;text-align:right">1.21</td><td style="background-color:#ffffff;color:#111111;text-align:right">1.06</td></tr>
<tr><td style="background-color:#f2f2f2;color:#111111">satisficing</td><td style="background-color:#f2f2f2;color:#111111;text-align:right">0.91</td><td style="background-color:#f2f2f2;color:#111111;text-align:right">0.79</td><td style="background-color:#f2f2f2;color:#111111;text-align:right">0.96</td><td style="background-color:#f2f2f2;color:#111111;text-align:right">1.26</td></tr>
<tr><td style="background-color:#ffffff;color:#111111">prospect-theory</td><td style="background-color:#ffffff;color:#111111;text-align:right">0.98</td><td style="background-color:#ffffff;color:#111111;text-align:right">0.96</td><td style="background-color:#ffffff;color:#111111;text-align:right">1.33</td><td style="background-color:#ffffff;color:#111111;text-align:right">0.79</td></tr>
<tr><td style="background-color:#f2f2f2;color:#111111">q-learning</td><td style="background-color:#f2f2f2;color:#111111;text-align:right">0.92</td><td style="background-color:#f2f2f2;color:#111111;text-align:right">0.86</td><td style="background-color:#f2f2f2;color:#111111;text-align:right">1.14</td><td style="background-color:#f2f2f2;color:#111111;text-align:right">1.42</td></tr>
<tr><td style="background-color:#ffffff;color:#111111">cultural-imitation</td><td style="background-color:#ffffff;color:#111111;text-align:right">0.94</td><td style="background-color:#ffffff;color:#111111;text-align:right">0.89</td><td style="background-color:#ffffff;color:#111111;text-align:right">1.17</td><td style="background-color:#ffffff;color:#111111;text-align:right">1.37</td></tr>
<tr><td style="background-color:#f2f2f2;color:#111111">consumat</td><td style="background-color:#f2f2f2;color:#111111;text-align:right">0.94</td><td style="background-color:#f2f2f2;color:#111111;text-align:right">0.91</td><td style="background-color:#f2f2f2;color:#111111;text-align:right">1.44</td><td style="background-color:#f2f2f2;color:#111111;text-align:right">1.79</td></tr>
<tr><td style="background-color:#ffffff;color:#111111">planned-behavior</td><td style="background-color:#ffffff;color:#111111;text-align:right">0.95</td><td style="background-color:#ffffff;color:#111111;text-align:right">0.92</td><td style="background-color:#ffffff;color:#111111;text-align:right">1.22</td><td style="background-color:#ffffff;color:#111111;text-align:right">0.97</td></tr>
</table>

![Two line charts over the years 1930 to 1940, one line for each of the seven behavior paradigms with a light band for the spread of the 30 seeds. Top: families remaining over the 79 at the start, falling slowly; black markers show the farms' 1.21 in 1935 and 0.85 in 1940, Morton County's population ratio of 0.53 in 1940, and the neighboring counties' mean of 0.73 with their range. Bottom: field patches over the number at the start, with markers for the census cropland ratios 1.36 and 1.54 (filled) and for cropland harvested alone, 0.54 and 0.59 (hollow).](file:info/paradigms-vs-record.png)

*Each paradigm's families and field patches over the 120 months, as ratios to month 0 (January 1930), from the 30 seeds of the experiment (1001 to 1030, default settings). The line is the mean of the seeds and the band runs from their 10th to their 90th percentile. The black markers are the census records: diamonds at the 1935 and 1940 censuses (month 60 and month 120) for farms (top) and for cropland harvested plus crop failure plus idle or fallow land (bottom, filled; cropland harvested alone is hollow); the black square is Morton County's population in 1940 over 1930, and the gray point with its bar is the mean and range of the seven neighboring counties. Drawn from the saved runs with matplotlib.*

![The same charts with one paradigm to each small panel and the other paradigms' means in gray, so each paradigm can be seen against the census markers: families remaining in the top two rows, field patches in the bottom two.](file:info/paradigms-vs-record-each.png)

*The same, one paradigm to a panel (the others in gray). Drawn from the saved runs with matplotlib.*

In the pictures, every paradigm's families fall step by step through the decade, none of them rising to the farms' 1935 marker, and at 1940 the lines run from below to above the farms' marker with none as low as Morton County's population; the field patches rise or fall by paradigm, with some above the cropland markers at 1940 and some below, and all above the markers for cropland harvested alone.

At month 120 the paradigms' families lie between 0.79 (`satisficing`) and 0.96 (`prospect-theory`) of the start, nearest the farms' 0.85 for `random-utility`, and all above the population's 0.53 for Morton County. At month 60 every paradigm is below 1, since the model's families can only leave, where the county's farms rose to 1.21. For field patches, `prospect-theory` is nearest the record at month 60 and `q-learning` at month 120; `consumat` is above it at month 120 and `prospect-theory` far below. No paradigm is nearest on every measure. The notebook gives the standard deviations and the gap between model and record for each paradigm, with its 95 percent interval over the seeds. The paradigms were not calibrated to these records; the census gives farms and cropland at three dates and population at two, and population counts every resident, not only farm families; a ratio that matches the record's is not evidence that a paradigm describes real families.

What this does not say: these are the model's results under its default settings only, at month 120 only. The paradigms were not calibrated to Morton County's records, and nothing here is a claim about what real families did.

### Values to check

- The dust storm fit uses 1924-1939, the same years the 1930s and 1920s periods run, so it is a calibration, not a test; 1940-1961 in the record could test it with more weather data. The 2013-22 period starts with normal rain before it, as the data has no earlier months.

- The farm economics (yield, costs, land and loan, and living costs) are round figures for western Kansas around 1930, set at the top of `setup`.

## The New Deal programs

Four federal programs of the 1930s, each with its own switch, all off to begin with, so runs with and without each can be compared. The experiment "New Deal policies" runs every combination of the four on the same ten seeds.

`policy-years` says when they apply:

- **"historical years"** (the default): each from its historical month (in the control decades, as many years into the decade as it began into the 1930s), with shelterbelts planted only through 1942. This needs `end-with-period?` on, so the run ends with its decade (setup stops with a message otherwise).

- **"whole run"**: each from the run's first month to its last, with or without `end-with-period?`.

`interest-source` picks interest on debt, and farm credit's rate, from `farm_mortgage_interest_rates.csv` ("recorded (data)", the default) or from `interest-rate` and `farm-credit-rate` ("slider").

### The Agricultural Adjustment Act: `crop-reduction-payments?`

**In force:** from May 1933. The Supreme Court struck it down in January 1936 (*United States v. Butler*); the Soil Conservation and Domestic Allotment Act (1936) and the AAA of 1938 followed.

**What it did:** paid wheat farmers about 30 cents a bushel on 54% of their 1928-32 production for cutting their acreage 20%.

**In the model:** each family's base is the acres it farms at its first harvest under the program. Then it decides, once, whether to sign a contract, by its behavior paradigm (the same one it follows in August), from two utilities: signing (its wheat cut to its limit, plus the payment) and declining (farming on as it is). That year's income is what the decision learns from. One that declines is not paid and has no limit; the monitor "homesteads under AAA contract" counts those that signed.

Each July a family under contract is paid `reduction-payment-rate` (30 cents a bushel) on `reduction-sign-up-share` (54%) of its base production (USDA ERS): its base acres at its own average yield over its harvests before the program, as the AAA paid on each farm's 1928-32 production. In return it keeps its wheat acres `required-cut` (20%) below its base (Hurt), so it can't expand past that, and fields beyond it go back to grass.

After 1936 the model carries on the same payments and limit, which is an assumption, as no rate for the Plains was found.

### Farm credit: `farm-credit?`

**In force:** from May 1933 (Emergency Farm Mortgage Act).

**What it did:** the Federal Land Banks and the Land Bank Commissioner refinanced farm mortgages at lower rates.

**In the model:** each July, before the year's interest, a family decides whether to refinance with a Federal Land Bank. It does when the land banks' rate is below what it pays and its debt is at most half the value of its land, the most a land bank lent (Federal Farm Loan Act of 1916). From then on it pays the land banks' rate: with `interest-source` at "recorded (data)", the land banks' and the Land Bank Commissioner's average each year (4.5% in 1934, 3.7% from 1938; Federal Reserve), and with "slider", `farm-credit-rate` (4.5%). The monitor "homesteads refinanced" counts them. The Land Bank Commissioner's second mortgages and the foreclosure moratoriums are not modeled.

### Soil conservation: `soil-conservation?`

**In force:** from April 1935 (Soil Conservation Service).

**What it did:** emergency wind erosion programs paid farmers to list their fields against the wind, 20 cents an acre in 1936.

**In the model:** each August a family may choose a fourth option of its behavior paradigm, **conserve**: keep its fields and list them against the wind for the coming year. Its utility is what the program pays, `ridge-plowing-payment` (20 cents an acre in 1936; Rothstein), less what the work costs, `ridge-plowing-cost` (an assumption), plus the wheat that the topsoil it would keep is worth: half of what the wind took from its fields over the last twelve months, at the base yield and this year's price.

The imitation and social paradigms spread the practice from neighbor to neighbor, as the demonstration farms and the soil conservation districts did (Hansen and Libecap). Listed ridges cut what the wind takes from a field by RWEQ's roughness factor (about 6 cm of ridge across the wind halves it). Rain wears them down (Lyles and Tatarko), by `ridge-wear-rate` (an assumption) for each normal month's rain.

### Shelterbelts: `shelterbelts?`

**In force:** planted each April, 1935 to 1942 (Prairie States Forestry Project).

**What it did:** planted more than 18,500 miles of tree rows across the Plains to break the wind.

**In the model:** each spring a family without a belt plants one to windward of its fields, with a chance of an eighth of `shelterbelt-share`, so that over the eight years about that share of them do. A belt cuts the wind by up to `belt-wind-cut` beside it, and by less farther off, to nothing at 20 times the trees' height (Agriculture and Agri-Food Canada). The trees grow `belt-growth` a year to `belt-height`. Southwest Kansas lay near the western edge of the Prairie States Forestry Project's zone, so `shelterbelt-share` is small (all four are assumptions).

### What the programs change

Monitors show what the programs paid this year, the fields listed and behind shelterbelts, and the families that chose to conserve last August. With every switch off, none of the programs acts, but the paradigms still have the fourth option: when conservation isn't offered, a family that picks it holds its fields instead, and the extra option can still change which random numbers a paradigm draws.

The model's README gives a run of the 1930s with soil conservation and shelterbelts on against one with them off, over 30 seeds each.

# Morton County background

The Dirty Thirties are the years when drought, dust storms, and the Depression together drove farm families off the High Plains. This part of the Info tells how Morton County, Kansas, came to that decade, and what came after. Each section ends with a line on what the model takes from it.

![Dust storm, 1936](file:info/dust-storm-1936-windmill.png "video:info/dust-storm-1936.mp4")

*Dust Storm (1936), an excerpt from The Plow That Broke the Plains, directed by Pare Lorentz. Internet Archive item CEP526, https://archive.org/details/CEP526; public domain according to the archive's metadata. In an app that plays video this picture plays the full film (2 minutes 22 seconds); in NetLogo it shows as a frame. The video file is in the model's `info/` folder.*

![Sand drifted against a fence, a frame from the 1936 film Dust Storm.](file:info/dust-storm-1936-drifted-sand.png)

*Sand drifted against a fence: a frame from the same film, "Dust Storm" (1936), Internet Archive item CEP526, public domain.*

## The place

Morton County is in the far southwest corner of Kansas, where Kansas, Colorado, and Oklahoma meet.
It was established on February 20, 1886 and organized on November 18, 1886, and the Cimarron Route of
the Santa Fe Trail crosses it [1]. The natural vegetation is short-grass prairie of blue grama and
buffalograss, with sand sagebrush and prickly pear in the sandy country along the Cimarron River [2].

**In the model:** the grass patches are this prairie; "topsoil" is the surface layer the grass held.

## Settlement and the wheat boom

Richfield, a trading post, was the first county seat; railroad building around 1913 led to the
founding of Elkhart, and a long dispute over the seat ended with Elkhart winning [1]. Across western Kansas, wartime demand for wheat, mechanized farm
machinery and, in the 1920s, falling wheat prices led to "millions of acres" of native grass being plowed [3].

Hurt's history of Kansas wheat farmers counts the change statewide: wheat grew from about 3.8 million acres in 1899 to 13.1 million
planted in 1929, and farmers in the southwestern counties "particularly contributed to the great plow up"
(Morton is one of the 25 counties of the survey he draws on); farms there averaged 283 acres by 1930 across Kansas, and the farm tractors and combines
that made it possible grew from 286 tractors in 1915 to 9,727 in 1930 in the survey area [15, pp. 72-73].

The county's own counts show the boom: 304 people in 1900, 1,333 in 1910, 3,177 in 1920, and 4,092 in
1930 [4]. Morton's own farm numbers, land in farms, and farm values for 1930, 1935, and 1940 are in the
Censuses of Agriculture; the model's `data/morton-county-census.csv` was read by hand from the 1935 and
1940 volumes' county tables (its dictionary gives the pages). The NASS archive page for the 1935 Kansas
volume lists six county tables (farms, land use, crops, farm size) [16].

**In the model:** the first wave of homesteads plows land in the 1920s' plow-up (`initial-farm-size`);
the price file is Kansas wheat's, not Morton's.

## The drought and the storms, 1931 to 1939

Western Kansas had known dry spells, but the drought that began in 1931 was worse than anyone could
remember, and four dry years left loose topsoil exposed to the wind [3].

On Black Sunday, April 14,
1935, a front with winds of about 60 miles per hour lifted topsoil into dust clouds hundreds of feet
high, and transport, schools, mills, and hospitals stopped [3]. A Kansas Historical Society archivist
writes that twenty deaths in Kansas were attributed to dust pneumonia and suffocation [5]. A National
Register nomination, citing Worster, says the most severe erosion in Morton County came between 1935
and 1938 [2].

The Dodge City record of dust-storm days (123 in 1937 in the model's file, from Chepil and others 1963)
is 100 miles from Morton, so it is a regional check, not Morton's own record [6].
Hurt reports that federal officials judged 78 percent of Morton County's land "highly susceptible" to wind
erosion in the early 1930s [15, pp. 74-75]; the model's soil-erodibility layer (the wind erodibility group) is the modern
counterpart of that judgment.

**In the model:** monthly rain and heat from the weather stations; dust-storm days from the three-year
rain shortfall; Black Sunday is not a scripted event; the model has no single day.

## Elkhart and Rolla

Elkhart, founded about 1913 with the railroad, is today's county seat [1]. Rolla's first post office opened in 1907 [17].
Rolla appears in the Kansas Historical Society's Black Sunday commentary only as the place in a photograph's
caption [5]. The Morton County Historical Museum is in Elkhart [7].

**In the model:** towns do not exist; families are the only people.

## Population loss

The Kansas census counts for Morton County fall from 4,092 in 1930 to 2,186 in 1940, 47% fewer, the largest drop
among Clark, Gray, Stevens, Haskell, and Morton counties in the file (the other four fell 15 to 31%) [4].
Kansas as a whole lost about 80,000 people over the decade, and 61% of its 1,851,024 people in 1930
lived on family farms [8]. Morton's count recovered to 2,610 in 1950 and 3,354 in 1960 [4]. Counts are
all residents, not farm families.

**In the model:** families leave when debt outgrows their land (`leave-chance`); the model's
departures are compared with the census change in relative terms, not as totals.

## The federal response

- **Land purchase.** Congress passed laws from 1932 allowing the government to buy land from farmers who "wanted out" [9].
  Under the National Industrial Recovery Act (1933) and the Emergency Relief Appropriations Act (1935)
  the purchases were first called Land Utilization Projects; the Bankhead-Jones Act of 1937 gave
  the Department of Agriculture custody [10][11]. In all about 11.3 million acres were held by the program, bought
  at an average of $4.40 an acre [12]; the Department of Agriculture's counsel adds that the Soil Conservation Service ran it
  from 1938 to 1954, that 2.6 million acres were acquired between 1938 and 1946, and that the whole cost $47.5 million [18].

- **Soil Conservation Service.** It managed the projects from 1938; the Secretary of Agriculture
  transferred them to the Forest Service in 1954 (19 Fed. Reg. 74, January 6, 1954, as the USDA counsel's primer cites it), and in 1960 about
  3.8 million acres, mostly on the Great Plains, were designated national grasslands (25 Fed. Reg. 5845, June 24, 1960) [18].

  This settles
  1954 (one encyclopedia says 1953 [12]); the 1960 day is given as June 20 [10][12] and June 23 [19], so "June 1960" is used here. On the Cimarron grassland, the
  Tunnerville Work Center was the SCS's base for revegetating the "denuded prairie" [9]. Its advice
  to Kansas farmers: strip and contour farming, restored pasture, and windbreaks [3].
  The Soil Conservation Act, signed April 27, 1935, created the Soil Conservation Service in the Department of Agriculture [22]; it followed Black Sunday in Kansas accounts [5].

- **Agricultural Adjustment Administration.** The Agricultural Adjustment Act was approved May 12, 1933 [13][15].
  For wheat, Hurt describes a benefit payment of about 30 cents a bushel on 54 percent of a farm's 1928-32
  base production, paid for by a 30-cent processing tax announced July 9, 1933, in return for a pledge to reduce
  acreage by up to 20 percent, a cut not imposed in 1933 because drought ruined the crop [15, pp. 74-77].

  Kansas wheat farmers had received
  $7.4 million in benefit checks by the end of 1933 and more than $93.1 million before the Supreme Court
  struck the Act down on January 6, 1936 (as a production control disguised as a tax); the Soil Conservation
  and Domestic Allotment Act, law on February 29, 1936, then paid farmers for planting soil-conserving crops [15, pp. 80-83].

  The ERS history
  gives the same Act's May 12, 1933 approval and the 1936 Act's purpose [13]. These are the numbers behind
  the model's `reduction-payment-rate` (30), `reduction-sign-up-share` (54), and `required-cut` (20).

- **Listing and shelterbelts.** The model includes a payment for listing (plowing furrows to hold the soil) and the shelterbelts of the Prairie States
  Forestry Project; the sources for both are under Credits.

**In the model:** switches for the AAA, farm credit, soil conservation, and shelterbelts; homesteads that
leave abandon their fields, and the model does **not** buy land: the buy-out is outside it.

## The Cimarron National Grassland

The Cimarron National Grassland, about 108,175 acres, is the only land in Kansas managed by the Forest Service,
and lies in Morton and Stevens counties [19] (the split between the two was not found). Its land is the land the federal government bought from failed farms
and rebuilt as grass; the National Grasslands were set up on June 20, 1960 from about 3.8 million acres
of former Land Utilization Projects [10][12]. The Forest Service's brochure records that the purchased
lands were "rejuvenated" by "the hard work of thousands" [9].

**In the model:** a later version of this model might mark the buy-out with a land class called "federal
grass". That would need the parcel boundaries checked against the Forest Service's data first, which has not been done.

## Recovery since

Kansas Historical Society: with effort and favorable weather the land recovered and Kansas again
became a major producer of food [3]. The Grassland is now managed by the Forest Service for wildlife, water conservation, livestock grazing, recreation, and
mineral production [19]. Natural gas was found in the county in the 1950s [1].
Later farming change: large-scale irrigation from the High Plains aquifer [20] began in the 1950s, and by 1994 the
Kansas Geological Survey found wells in parts of Grant and Morton counties down an average of 150 feet [23]. The Conservation Reserve Program, created by the Food Security Act of 1985 and
enrolling farmland from 1986, aimed first at reducing erosion on highly erodible cropland [21]; Morton County's
enrollment is not sourced.

## What the model leaves out

Black Sunday as an event; people moving to other places and where they went (McLeman and others
review the evidence [14]); the Resettlement Administration's and Land Utilization Program's buying;
the Santa Fe Trail and the Ogallala; towns, schools, and railroads; cattle; the farms' real owners
and borders (starting farms are drawn to fit the census); and every personal story.

# How to cite

Tuoti, T. (2026). *Dust Bowl on a Real Place: Morton County, Kansas* (version 1.0.1) [NetLogo model]. GitHub: https://github.com/well-noted/dust-bowl-abm.

# Credits and references

## Sources for the model

**The wind's equations**

- Fryrear, D.W., C.L. Chen and C. Lester (2001). Revised Wind Erosion Equation. *Annals of Arid Zone* 40(3): 265-279.

- Fryrear, D.W., A. Saleh, J.D. Bilbro, H.M. Schomberg, J.E. Stout and T.M. Zobeck (1998). *Revised Wind Erosion Equation (RWEQ).* Technical Bulletin No. 1, USDA Agricultural Research Service.

**How fast soil dries**

- Jarrah, M., S. Mayel, J. Tatarko, R. Funk and K. Kuka (2020). A review of wind erosion models: data requirements, processes, and validity. *Catena* 187: 104388. doi:10.1016/j.catena.2019.104388 (its equation 12).

- Samani, Z.A., and M. Pessarakli (1986). Estimating potential crop evapotranspiration with minimum data in Arizona. *Transactions of the ASAE* 29(2): 522-524, March-April 1986 (a technical note).

- Shahidian, S., R. Serralheiro, J. Serrano, J. Teixeira, N. Haie and F. Santos (2012). Hargreaves and other reduced-set methods for calculating evapotranspiration. In *Evapotranspiration: Remote Sensing and Modeling*, InTech (its equation 5).

- McElroy, C. (2025). Weather Information for Garden City, 2024. *Kansas Agricultural Experiment Station Research Reports* 11(4). doi:10.4148/2378-5977.8710 (its Table 1: pan evaporation, 1991-2020 averages).

**Literature behind the model's rules**

- Chepil, Siddoway and Armbrust (1963), listed under Data: dust storms follow the climate of the three years before; wind erosion grows with the cube of wind speed; about 80% of Dodge City's dust storms come from January through May.

- Forman, S.L., M. Sweeney, and L. Marin (2026). A review of the causes and consequences of the 1930s Dust Bowl Drought, Southern Great Plains, U.S.A. *Frontiers in Earth Science* 14. doi:10.3389/feart.2026.1879741.

**New Deal programs**

- Hurt, R.D. (2000). Kansas wheat farmers and the AAA. *Kansas History* 23(1-2): 72-87. https://www.kansashistory.gov/publicat/history/2000springsummer_hurt.pdf, retrieved 2026-10-29. The AAA sought a 20% acreage cut for the 1934 and 1935 crops; Kansas signed 97,812 wheat allotment contracts by the end of 1933.

- U.S. Department of Agriculture, Economic Research Service (1984). *History of Agricultural Price-Support and Adjustment Programs, 1933-84*. Agriculture Information Bulletin 485. https://ers.usda.gov/sites/default/files/_laserfiche/publications/41988/50846_aib485a.pdf, retrieved 2026-10-29. Wheat adjustment payments of about 30 cents a bushel on 54% of a farm's 1928-32 production, for the 1933, 1934 and 1935 crops.

- Board of Governors of the Federal Reserve System, Finance and Economics Discussion Series 2013-33. https://www.federalreserve.gov/pubs/feds/2013/201333/index.html, retrieved 2026-10-29. Federal Land Bank rates of 4.5% to 5%, 1933-35, and the lenders' average rates (figure 4, listed under Data).

- Federal Farm Loan Act (July 17, 1916): a Federal Land Bank loan could not exceed 50% of the value of the land mortgaged and 20% of its permanent insured improvements. https://en.wikipedia.org/wiki/Federal_Farm_Loan_Act, retrieved 2026-10-30.

- *United States v. Butler*, 297 U.S. 1 (1936): the Supreme Court held the AAA's processing tax unconstitutional, January 6, 1936.

- Kansas State University Cooperative Extension Service. *Kansas Cooperative Extension History, 1914-1989*, chapter 3. https://extension.k-state.edu/historicpublications/pubs/Ext_Hist_Ch_3_p91-132.pdf, retrieved 2026-10-29. Wheat adjustment payments in Kansas of $35,416,227 by November 30, 1934, on 97,357 contracts with 12,396,345 base acres.

- Hansen, Z.K., and G.D. Libecap (2004). Small farms, externalities, and the Dust Bowl of the 1930s. *Journal of Political Economy* 112(3): 665-694. doi:10.1086/383102.

- Woodruff, N.P., and F.H. Siddoway (1965). A wind erosion equation. *Soil Science Society of America Proceedings* 29(5): 602-608. The ridge roughness factor K; the USDA ARS wind erosion publications, https://infosys.ars.usda.gov/WindErosion/, retrieved 2026-10-29. Lyles, L., and J. Tatarko, on the persistence of ridges under rain.

- Rothstein, A. (1936). Farmer listing his field under the wind erosion control program, 20 cents an acre for his work, Liberal, Kansas. Farm Security Administration photograph, March 1936. https://photo12.com/en/image/gls18a10_027, retrieved 2026-10-29.

- Lorentz, P., director (1936). Dust Storm, an excerpt from The Plow That Broke the Plains. Internet Archive item CEP526 (the archive spells the director's name "Lorenz"). https://archive.org/details/CEP526. Public domain according to the archive's metadata. The video and frames of it are in `info/`.

- Agriculture and Agri-Food Canada, Prairie Farm Rehabilitation Administration. Field shelterbelts. https://bac-lac.wayback.archive-it.org/web/20061210072616/http:/agr.gc.ca/pfra/shelterbelt/fieldbelts_e.htm, retrieved 2026-10-29. Wind is reduced up to 20 times a belt's height downwind.

- *Encyclopedia of the Great Plains*, Prairie States Forestry Project. https://plainshumanities.unl.edu/encyclopedia/doc/egp.pe.055.html, retrieved 2026-10-29. Planting 1935-1942, more than 18,500 miles of shelterbelts.

**Behavior paradigms** (from the behavior paradigm library of Logos modeling software, `behavior.nls`; each paradigm's source)

- Random utility: McFadden, D. (1974). Conditional logit analysis of qualitative choice behavior. In P. Zarembka (ed.), *Frontiers in Econometrics*. Academic Press.

- Satisficing: Simon, H.A. (1955). A behavioral model of rational choice. *Quarterly Journal of Economics* 69(1): 99-118.

- Prospect theory: Kahneman, D., and A. Tversky (1979). Prospect theory: an analysis of decision under risk. *Econometrica* 47: 263-291; Prelec, D. (1998). The probability weighting function. *Econometrica* 66: 497-527.

- Q-learning: Watkins, C.J.C.H., and P. Dayan (1992). Q-learning. *Machine Learning* 8: 279-292.

- Cultural imitation: Boyd, R., and P.J. Richerson (1985). *Culture and the Evolutionary Process*. University of Chicago Press.

- Consumat: Jager, W., and M.A. Janssen (2000). An institutional framework for modelling consumptive behaviour (the consumat approach).

- Planned behavior: Ajzen, I. (1991). The theory of planned behavior. *Organizational Behavior and Human Decision Processes* 50(2): 179-211.

**Morton County background** (numbered as cited in that section)

1. Kansas Historical Society. "Morton County, Kansas." Kansapedia, created Feb 2010, modified Aug 2023. https://www.kansashistory.gov/kansapedia/morton-county-kansas/15320

2. Barry, John R., and Amanda K. Loughlin. National Register of Historic Places Registration Form, "Santa Fe Trail, Cimarron National Grassland Segment 3," listed April 3, 2013; cites Worster, *Dust Bowl: The Southern Plains in the 1930s* (Oxford University Press, 2004), 28 and 30. https://www.kansashistory.gov/resource/national_register/nominationsNRDB/Morton_sft_cimarron_national_grassland_segment3_NR.pdf

3. Kansas Historical Society. "Dust Bowl." Kansapedia, created June 2003, modified March 2016. https://www.kansashistory.gov/kansapedia/dust-bowl/12040

4. Forstall, Richard L. 1995. *Kansas: Population of Counties by Decennial Census, 1900 to 1990.* U.S. Bureau of the Census, March 27, 1995.

5. Keckeisen, Katie. "Remembering Black Sunday, April 14, 1935." Kansas Public Radio, April 14, 2023. https://kansaspublicradio.org/commentaries/2023-04-14/remembering-black-sunday-april-14-1935

6. Chepil, W.S., F.H. Siddoway and D.V. Armbrust. 1963. Climatic index of wind erosion conditions in the Great Plains. *Soil Science Society of America Proceedings* 27(4): 449-452.

7. USDA Forest Service. *The Sea of Grass Auto Tour*, Cimarron National Grassland brochure (names the Morton County Historical Museum, Elkhart). https://www.fs.usda.gov/media/260131

8. Kansas Historical Society. "Kansas - 1930s." Kansapedia, created March 2009, modified July 2017. https://www.kansashistory.gov/kansapedia/kansas-1930s/11961

9. USDA Forest Service, as 7 (history section; Tunnerville Work Center).

10. Putz, Michelle. "More than meets the eye." USDA Forest Service, Rocky Mountain Region, August 16, 2024. https://www.fs.usda.gov/about-agency/features/more-meets-eye

11. USDA Forest Service. *National Grasslands Management: A Primer*, Appendix I, "Legislative History, Public Law 210, 75th Cong." (Bankhead-Jones Farm Tenant Act). https://fs.usda.gov/grasslands/documents/primer/App_I_Pos_Legis_History.pdf

12. Moul, Francis. "National Grasslands." *Encyclopedia of the Great Plains*, University of Nebraska-Lincoln. https://plainshumanities.unl.edu/encyclopedia/doc/egp.sr.039.html

13. Bowers, Douglas, Wayne D. Rasmussen and Gladys L. Baker. 1984. *History of Agricultural Price-Support and Adjustment Programs, 1933-84.* USDA Economic Research Service, AIB-485. https://www.ers.usda.gov/publications/41994

14. McLeman, Robert A., Juliette Dupre, Lea Berrang Ford, James Ford, Konrad Gajewski and Gregory Marchildon. 2014. What we learned from the Dust Bowl: lessons in science, policy, and adaptation. *Population and Environment* 35(4): 417-440. https://doi.org/10.1007/s11111-013-0190-z.

15. Hurt, R. Douglas. "Prices, Payments, & Production: Kansas Wheat Farmers and the Agricultural Adjustment Administration, 1933-1939." *Kansas History* (Spring/Summer 2000), beginning p. 72. https://www.kansashistory.gov/publicat/history/2000springsummer_hurt.pdf

16. USDA NASS. "1935 - Kansas - AgCensus," Census of Agriculture historical archive. https://www.nass.usda.gov/publications/agcensus/archive/census-parts/1935-kansas

17. Kansas Historical Society. "Kansas Post Offices, 1828-1961" (Rolla, Morton County, established August 31, 1907). https://www.kansashistory.gov/geog/geog_postoffices/search/county:MT

18. Olson, Eric. *National Grasslands Management: A Primer.* USDA Office of the General Counsel, November 1997, pp. 6-7 and notes 10, 14, 15. https://www.fs.usda.gov/grasslands/documents/primer/NG_Primer.pdf

19. USDA Forest Service. "Cimarron National Grassland," Pike-San Isabel National Forests and Cimarron and Comanche National Grasslands, and "The National Grasslands Story." https://www.fs.usda.gov/r02/psicc/about-area/cimarron-national-grassland and https://www.fs.usda.gov/managing-land/national-forests-grasslands/national-grasslands/about-us

20. Buchanan, Rex C., B. Brownie Wilson, Robert R. Buddemeier and James J. Butler, Jr. "The High Plains Aquifer." Kansas Geological Survey Public Information Circular 18, revised January 2015. https://www.kgs.ku.edu/Publications/pic18/

21. USDA Economic Research Service. *The Conservation Reserve Program: Economic Implications for Rural America*, AER-834. https://ers.usda.gov/sites/default/files/_laserfiche/publications/41665/18594_aer834a_1_.pdf

22. USDA Natural Resources Conservation Service. "Brief History of NRCS" (the Soil Conservation Act, Public Law 74-46, signed April 27, 1935). https://www.nrcs.usda.gov/about/history/brief-history-nrcs

23. Kansas Geological Survey. News release on water levels in the High Plains aquifer, 1994 (parts of Grant and Morton counties: an average decline of 150 feet since large-scale irrigation began in the 1950s). https://www.kgs.ku.edu/General/News/94_releases/waterlev.html

## Data

**The place, the wind and the rain** (each file in `data/` has a `.dictionary.toml` with its source, the day it was fetched and its license; all of it is the work of U.S. government agencies and in the public domain)

- Elevation courtesy of the U.S. Geological Survey, 3D Elevation Program.

- Soils: Soil Survey Staff, Natural Resources Conservation Service, United States Department of Agriculture, Soil Survey Geographic (SSURGO) Database.

- Survey grid: Bureau of Land Management, National Public Land Survey System (provided as is; not a legal survey).

- Wind: NOAA National Centers for Environmental Information, Global Historical Climatology Network hourly.

- Rain: NOAA, Global Historical Climatology Network - Daily.

- Farms: U.S. Bureau of the Census, Census of Agriculture, 1935 and 1940.

**Saved runs** (in `analysis/data/`, with the analysis notebook; each file has a `.dictionary.toml` with its source, license and error; model output, GPL-3.0-or-later)

- `d5-per-seed.csv`: 240 runs of the model, 8 settings with 30 seeds each. `paradigms/per-run-summary.csv` and `paradigms/per-month.csv`: 210 runs of the experiment "Homesteads paradigm tournament", 7 paradigms with 30 seeds each, at the end and month by month. `census_county_population_kansas_1900_1990.csv`: the population file of the data below, copied for the notebook.

**What the model reads at setup** (in `dustbowl-data`; each file has a `.dictionary.toml` with its citation and retrieval date)

- Menne, M.J., I. Durre, B. Korzeniewski, S. McNeill, K. Thomas, X. Yin, S. Anthony, R. Ray, R.S. Vose, B.E. Gleason, and T.G. Houston (2012). Global Historical Climatology Network - Daily (GHCN-Daily), Version 3. NOAA National Climatic Data Center. doi:10.7289/V5D21VHZ. Stations Dodge City (USW00013985), Ashland (USC00140365), Cimarron (USC00141522) and Hugoton (USC00143855): 1930-1939 (`dust_bowl_weather_daily_1930s.csv`, retrieved 2026-10-27); 1900-1929 (`ghcnd_baseline_1900_1929.csv`) and 2013-2022 (`ghcnd_recent_2013_2022.csv`), through NOAA NCEI's Access Data Service, retrieved 2026-10-28.

- USDA National Agricultural Statistics Service, Kansas Field Office (2023). *Kansas Wheat History*. Manhattan, Kansas, October 2023. Table of acres planted and harvested, yield, production, price and farm value, 1866-2023 (`kansas_wheat_history_1866_2023.csv`). https://www.nass.usda.gov/Statistics_by_State/Kansas/Publications/Cooperative_Projects/KS-wheat-history23.pdf, retrieved 2026-10-28.

- Chepil, W.S., F.H. Siddoway, and D.V. Armbrust (1963). Climatic index of wind erosion conditions in the Great Plains. *Soil Science Society of America Proceedings* 27(4): 449-452. Table 1 (`dodge_city_dust_storms_1924_1961.csv`). https://infosys.ars.usda.gov/WindErosion/publications/Andrew_pdf/793.pdf, retrieved 2026-10-28.

- Forstall, R.L. (1995). *Kansas: Population of Counties by Decennial Census, 1900 to 1990*. Population Division, U.S. Bureau of the Census (`census_county_population_kansas_1900_1990.csv`). Internet Archive copy of http://www.census.gov/population/cencounts/ks190090.txt, captured 2011-05-13, retrieved 2026-10-28.

- U.S. Bureau of Labor Statistics. Consumer Price Index for All Urban Consumers: All Items in U.S. City Average [CPIAUCNS], retrieved from FRED, Federal Reserve Bank of St. Louis (`fred_cpiaucns_1913_2026.csv`). https://fred.stlouisfed.org/series/CPIAUCNS, retrieved 2026-10-28.

- Farm mortgage interest rates (`farm_mortgage_interest_rates.csv`; its dictionary gives each year's basis), retrieved 2026-10-29:

  - Board of Governors of the Federal Reserve System, Finance and Economics Discussion Series 2013-33, *A Primer on Farm Mortgage Debt Relief Programs during the 1930s*, figure 4: average interest rates on outstanding loans by lender group, 1933-1946. https://www.federalreserve.gov/pubs/feds/2013/201333/table_data.html

  - Federal Reserve Bank of Kansas City, Agricultural Credit Survey: fixed interest rates on farm real estate loans, Kansas, by quarter (2013-2022 used). https://www.kansascityfed.org/documents/7621/Q226-fixedinterestrates.xlsx

  - Kansas State College Agricultural Experiment Station (1948). Circular 246: the average rate on farm mortgages, 6% in 1910 and 6.4% at its peak in 1923. https://extension.k-state.edu/historicpublications/pubs/SC246.pdf

  - Wickens, D.L. (1932), p. 63, as cited in FEDS 2013-33: 6.1% in 1928.

  - U.S. Bureau of the Census, Census of Agriculture 1940, Farm Mortgages and Farm Taxes, table 27: full owners' farms by rate of interest, 1940 and 1920, by state (Kansas's averages, about 6.1% and 5.1%, a cross-check). https://www.nass.usda.gov/AgCensus/archive/files/1940-Farm_Mortgages_and_Farm_Taxes-TABLES_FOR_THE_GEOGRAPHIC_DIVISIONS_AND_STATES-1288-Table-27.pdf

## Software

- Wilensky, U. (1999). NetLogo. Center for Connected Learning and Computer-Based Modeling, Northwestern University, Evanston, IL. http://ccl.northwestern.edu/netlogo/

- Logos modeling software, for the pictures rendered in it and for the behavior paradigm library. GitHub: https://github.com/well-noted/Logos

# Copyright and license

Copyright 2026 Thomas Tuoti.

This model is free software: you can redistribute it and modify it under the terms of the GNU General Public License as published by the Free Software Foundation, either version 3 of the License, or (at your option) any later version. https://www.gnu.org/licenses/gpl-3.0.html

The data files keep their own terms, listed under Data.
