"""Build Dust-Bowl-real-place-native.nlogox: the sister model with its place and its wind taken
through the landscape extension (docs/dustbowl-real-place-design.md, stage D6; docs/
landscape-design.md, stage 6), for Logos's native engine.

    python tools/build_native.py

It reads the model as tools/build_model.py built it (Dust-Bowl-real-place.nlogox and
src/real-place.nls) and applies the changes below, each of which must match exactly once:

  1. the model declares the landscape extension, and includes real-place-native.nls in place of
     real-place.nls and wind-erosion.nls (the plain-NetLogo wind step is not used);
  2. read-place reads the world this folder holds (logos.toml and data/) with
     landscape:load-world, landscape:apply-layer and landscape:series, under the era set that
     wind-record names: "land-1935-weather-2017" (the model as built) or "as-it-was" (Dodge
     City's wind of 1935);
  3. wind-erosion is one command, landscape:wind-step, for a spell of wind (landscape:last-wind gives its account), in place of the
     factors and the sweep in NetLogo code; it takes the number of bins and the Weibull shape
     where the plain model takes the list of bins;
  3b. read-place and wind-erosion run their work with local randomness (tools/wrappers.py): asking
     all the patches shuffles them and so draws random numbers, which would move the random stream
     and with it where setup sites the farms. Both halves of the shipped model do it, so neither
     takes anything from the model's own stream there;
  4. patches carry nine more variables, which hold the step's inputs and outputs, and two for
     the views (soil-taken and soil-laid, the wind's work on each patch since setup), which
     nothing in the model reads;
  5. the 3D view's own words (tools/view_words.py: comment lines and two reporters) go into both halves of the shipped
     model, in place of the one comment line that named the view's first height and color.

The shipped files are the native model and the plain model in one (see the end of this script):
NetLogo runs the plain half, Logos's engine the native half. For their numbers to be the same
to the bit, the plain half differs from the sister model in a few ways, all in tools/wrappers.py:
the rose is taken over its sum (the extension wants shares that sum to 1), a spell is totalled
before it is added to the model's variables and account (as the step returns it), a period's rain
is the spell's rain times the period's share of the days, and powers are written exp (y ln x),
which is the step's own arithmetic. The step sweeps each heading's periods one after another,
as the plain wind code does.
"""
import pathlib
import re
import sys

here = pathlib.Path(__file__).resolve().parents[1]


def once(body, old, new, what):
    if body.count(old) != 1:
        sys.exit(f"{what}: found {body.count(old)} times, expected once:\n{old[:200]}")
    return body.replace(old, new)


def procedure(body, name, new):
    """Replace a whole procedure, from its `to` line to its `end`."""
    found = re.findall(r"^to(?:-report)? " + re.escape(name) + r"\b.*?^end\n", body, flags=re.S | re.M)
    if len(found) != 1:
        sys.exit(f"procedure {name}: found {len(found)} times")
    return body.replace(found[0], new)


# ---- the model ----------------------------------------------------------------------------------
# The sister model as tools/build_model.py builds it, kept in src/ (the shipped Dust-Bowl-real-place.nlogox is
# written from it below, with the native model's arithmetic).
model = (here / "src" / "Dust-Bowl-real-place-sister.nlogox").read_text(encoding="utf-8")
import view_words  # noqa: E402  (tools/, which is on the path when this script runs)

# The 3D view's words go into the plain half as well, so that the two halves differ only where they must.
model = view_words.add(model)
plain_model = model

model = once(
    model,
    '__includes [ "behavior.nls" "wind-erosion.nls" "real-place.nls" ]\n',
    '__includes [ "behavior.nls" "real-place-native.nls" ]\n\n'
    "; This is the model for a native engine: the place and the wind's erosion are taken\n"
    "; through the landscape extension (landscape:load-world, landscape:apply-layer,\n"
    "; landscape:series, landscape:wind-step). Dust-Bowl-real-place.nlogox is the same model in\n"
    "; plain NetLogo. Made by tools/build_native.py, which lists every difference.\n",
    "includes",
)
model = once(model, "extensions [ csv ]\n", "extensions [ csv landscape ]\n", "extensions")
model = once(
    model,
    "  wind-loss wind-deposit wind-dust  ; what the wind took, laid down and lifted as dust since the last settling, kg/m2\n",
    "  wind-loss wind-deposit wind-dust  ; what the wind took, laid down and lifted as dust since the last settling, kg/m2\n"
    "  ; What landscape:wind-step reads and writes for a spell of wind:\n"
    "  w-sand w-silt w-clay w-om w-caco3  ; the soil at the surface now, percent (soil-now)\n"
    "  w-ridge                            ; the height of what is left of the listed ridges, cm\n"
    "  w-shelter                          ; how much a shelterbelt cuts the wind over the patch (shelter, a reporter), 0 to 1\n"
    "  w-loss w-deposit w-dust            ; what the spell took, laid down and lifted as dust, kg/m2\n"
    "  ; For the views (nothing in the model reads them):\n"
    "  soil-taken soil-laid               ; what the wind has taken from the patch and laid on it since setup, kg/m2\n",
    "patches-own",
)
model = once(
    model,
    "  wind-erosion (30 - min (list 30 dust-days-this-month)) month-wind-speed (landscape-wind-bins wind-bins (item m wind-shapes)) (item m wind-roses)\n",
    "  wind-erosion (30 - min (list 30 dust-days-this-month)) month-wind-speed wind-bins (item m wind-shapes) (item m wind-roses)\n",
    "the ordinary wind",
)
model = once(
    model,
    "  wind-erosion days (storm-wind-factor * month-wind-speed) [ 1 ] (landscape-wind-rose-from (list storm-from))\n",
    "  wind-erosion days (storm-wind-factor * month-wind-speed) 1 2 (landscape:wind-rose-from (list storm-from))\n",
    "the storm's wind",
)
if "landscape-wind-" in re.sub(r";[^\n]*", "", model):
    sys.exit("the model still calls the plain-NetLogo wind step")

# ---- real-place-native.nls ------------------------------------------------------------------------
place = (here / "src" / "real-place.nls").read_text(encoding="utf-8")

place = once(
    place,
    "; wind takes and lays down soil by the Revised Wind Erosion Equation carried along the wind\n"
    "; (wind-erosion.nls), with every kilogram accounted for.\n",
    "; wind takes and lays down soil by the Revised Wind Erosion Equation carried along the wind\n"
    "; (landscape:wind-step), with every kilogram accounted for.\n"
    ";\n"
    "; This is real-place.nls for a native engine, made by tools/build_native.py: read-place\n"
    "; and wind-erosion go through the landscape extension; the rest is the same.\n",
    "the header",
)

place = procedure(
    place,
    "read-place",
    '''to read-place  ; observer procedure
  ; The place, through the landscape extension: the world this model's folder holds (logos.toml
  ; names each layer's file under data/ and its column, with its source's era, basis and
  ; SHA-256). The era set decides whose wind it is: wind-record chooses Dodge City's of 2017
  ; (the model as built: the land of 1935 under the wind of 2017) or what was recorded of 1935.
  landscape:use-era-set ifelse-value wind-record = "Dodge City 1935" [ "as-it-was" ] [ "land-1935-weather-2017" ]
  landscape:load-world
  ; The window's patches: elevation, the survey's section and quarter section, and the soil
  ; survey's dominant soil of each patch: its wind erodibility, capability class, and its
  ; surface horizon and the one below it.
  landscape:apply-layer "relief" elevation
  landscape:apply-layer "section" section-id
  landscape:apply-layer "quarter" quarter-id
  landscape:apply-layer "soil-weg" soil-weg
  landscape:apply-layer "soil-wei" soil-wei
  landscape:apply-layer "capability" cap-class
  landscape:apply-layer "soil-depth-cm" soil-depth
  landscape:apply-layer "soil-density" soil-density
  landscape:apply-layer "soil-awc" soil-awc
  landscape:apply-layer "sand" w-sand
  landscape:apply-layer "silt" w-silt
  landscape:apply-layer "clay" w-clay
  landscape:apply-layer "organic-matter" w-om
  landscape:apply-layer "caco3" w-caco3
  ask patches [ set top-soil (list w-sand w-silt w-clay w-om w-caco3) ]
  landscape:apply-layer "sub-sand" w-sand
  landscape:apply-layer "sub-silt" w-silt
  landscape:apply-layer "sub-clay" w-clay
  landscape:apply-layer "sub-organic-matter" w-om
  landscape:apply-layer "sub-caco3" w-caco3
  ask patches [
    set sub-soil (list w-sand w-silt w-clay w-om w-caco3)
    set soil-depth soil-depth / 100
    set soil-density soil-density * 1000
    ; What a topsoil of 1 weighs: the surface horizon's depth times its bulk density, kg/m2.
    set soil-mass soil-depth * soil-density
  ]
  ; Each quarter section's patches, by its number, so that claiming land is quick.
  let n 1 + max [ quarter-id ] of patches
  set quarter-patches map [ q -> patches with [ quarter-id = q ] ] range n
  ; The county at each Census of Agriculture: farms, their land and cropland, and the value of
  ; land and buildings an acre.
  set county-census but-first landscape:series "census"
  ; The wind of each calendar month: its mean speed (m/s), the shape of its distribution of
  ; speeds, and the share of its winds from each of eight headings. It is Dodge City's wind
  ; carried to this place, since no wind speeds were recorded here in the 1930s; the era set
  ; chose the year.
  let wind-rows but-first landscape:series "wind"
  set wind-means map [ row -> item 1 row ] wind-rows
  set wind-shapes map [ row -> item 2 row ] wind-rows
  set wind-roses map [ row -> sublist row 3 11 ] wind-rows
  ; How fast soil dries after rain (soil-drying-formula): RWEQ's evaporation coefficient as Fryrear,
  ; Chen and Lester (2001) print their equation 5, 0.00162, or ten times that, which may be
  ; what was meant.
  set evaporation-coefficient ifelse-value soil-drying-formula = "ten times faster (0.0162)" [ 0.0162 ] [ 0.00162 ]
  ; The mean days with rain in each calendar month, 1900 to 1929, and each month of the 1930s.
  let rain-rows but-first landscape:series "rain-days"
  set normal-rain-days map [ m -> mean map [ row -> item 2 row ] filter [ row -> item 0 row < 1930 and item 1 row = m + 1 ] rain-rows ] range 12
  set period-rain-days rain-rows
  ; Listing ridges run across the wind that does the damage: the pair of opposite headings from
  ; which the most strong wind comes over the year (north and south, by Dodge City's record).
  let by-axis map [ k -> sum map [ rose -> item k rose + item (k + 4) rose ] wind-roses ] range 4
  set listing-across 45 * position (max by-axis) by-axis
  ; The sun: the solar radiation that reaches the ground in each calendar month, MJ/m2 a day,
  ; as 0.6 of what reaches the top of the air at this latitude (an assumption: the share for
  ; clear, dry plains; no radiation was measured). RWEQ's soil wetness takes it.
  set solar-by-month map [ m -> 0.6 * sun-above (15 + 30.4 * m) 37.2 ] range 12
  set place-read? true
end
''',
)

place = procedure(
    place,
    "wind-erosion",
    '''to wind-erosion [ days speed bins spread rose ]  ; observer procedure
  ; (The month's ordinary wind takes its speeds from all the month's hours, the strongest
  ; among them, and the storm days then blow a steady strong wind besides: the strong winds
  ; are in both, which errs toward more erosion. Storm days are also given the month's average
  ; soil wetness, though storms come on dry days, which errs toward less.)
  ; days days of wind of mean speed speed (m/s at 10 m) over the whole area, its speeds spread
  ; in bins bins of a Weibull distribution whose shape is spread, and its directions as rose
  ; says. One
  ; call of landscape:wind-step: the Revised Wind Erosion Equation gives each patch the most
  ; soil the wind can carry over it and how fast it fills, from the month's weather and the
  ; patch's soil, cover, ridges and shelter; the soil is then carried from patch to patch
  ; along the wind, picked up from bare ground and laid down where cover or shelter slows the
  ; wind. A spell longer than 15 days is so many equal periods. Each patch's loss, deposit and
  ; dust are added to wind-loss, wind-deposit and wind-dust (kg/m2); the account is added to
  ; wind-account.
  if days <= 0 or speed <= 0 [ stop ]
  ; The data's shares are rounded to five decimals and sum to 0.99999 or 1.00001; the extension
  ; wants a rose that sums to 1, so each share is taken over their sum (a change of at most
  ; one part in a hundred thousand in a share).
  set rose map [ share -> share / sum rose ] rose
  let m month - 1
  ; The soil's wetness: the month's rain and rain days spread evenly over the spell.
  let rain month-rain
  ask patches [
    set wind-avail topsoil * soil-mass
    set w-sand soil-now 0
    set w-silt soil-now 1
    set w-clay soil-now 2
    set w-om soil-now 3
    set w-caco3 soil-now 4
    set w-ridge listing-height * ridge
    set w-shelter shelter
  ]
  ; Listed ridges run across the wind that does the damage (listing-across, from the wind
  ; data): along the heading a quarter turn from it, so a wind from another heading meets
  ; them at an angle and they protect less.
  landscape:wind-step (list
    (list "speed" speed) (list "rose" rose) (list "days" days)
    (list "bins" bins) (list "weibull-k" spread)
    (list "rain" (item 0 rain * days / 30)) (list "rain-days" (item 1 rain * days / 30))
    (list "temperature" month-temperature) (list "solar" item m solar-by-month)
    (list "evaporation-coefficient" evaporation-coefficient)
    (list "roughness-length" roughness-length)
    [ "sand" "w-sand" ] [ "silt" "w-silt" ] [ "clay" "w-clay" ] [ "organic-matter" "w-om" ] [ "caco3" "w-caco3" ]
    [ "cover" "cover" ] [ "shelter" "w-shelter" ]
    [ "ridge-height" "w-ridge" ] [ "ridge-spacing" 100 ] (list "ridge-heading" (listing-across + 90))
    (list "fine-share" (dust-share / 100))
    [ "available" "wind-avail" ]
    [ "loss" "w-loss" ] [ "deposit" "w-deposit" ] [ "dust" "w-dust" ])
  let account landscape:last-wind
  ask patches [
    set wind-loss wind-loss + w-loss
    set wind-dust wind-dust + w-dust
    set wind-deposit wind-deposit + w-deposit
    set soil-taken soil-taken + w-loss
    set soil-laid soil-laid + w-deposit
  ]
  set wind-account (map + wind-account account)
end
''',
)
if "landscape-wind-" in re.sub(r";[^\n]*", "", place):
    sys.exit("real-place-native.nls still calls the plain-NetLogo wind step")

# `ask` over all the patches shuffles them, which draws random numbers. The plain model's read-place
# asks one patch at a time and draws none, and its wind code draws its own, different number; the
# extension's calls need no `ask` at all. So that the model's setup leaves the random stream where
# the plain model's does (and with it the farms it sites), the asks that only prepare the
# extension's calls run with local randomness, which puts the generator back as it was.
import wrappers  # noqa: E402
from wrappers import READ_PLACE_WRAPPER, WIND_WRAPPER, READ_PLACE_HEAD, WIND_HEAD, plain_with_wrappers  # noqa: E402

place = once(place, "to read-place  ; observer procedure\n", READ_PLACE_WRAPPER, "read-place's wrapper")
place = once(
    place,
    "to wind-erosion [ days speed bins spread rose ]  ; observer procedure\n",
    WIND_WRAPPER,
    "wind-erosion's wrapper",
)

# ---- the shipped files: one model NetLogo runs as plain NetLogo and Logos runs natively ------------
# Thomas, 2026-11-12: the native model must open and run in NetLogo 7.0.4 too. So the files written
# here are NetLogo-first: their live code is the plain model (the sister's code) and every place the
# native model differs is a native block (tools/native_blocks.py; crates/logos-syntax/src/native.rs):
# the native lines held as comments, the plain lines live. Logos's engine compiles the native
# lines; NetLogo runs the plain ones. By construction the native view of the files is this script's
# native model and the plain view is the sister's code; tests/test_dual.py checks both.
sys.path.insert(0, str(here.parents[1] / "tools"))
sys.path.insert(0, str(here / "tools"))
import native_blocks  # noqa: E402


def code_of(text):
    m = re.search(r"<code><!\[CDATA\[(.*?)\]\]></code>", text, flags=re.S)
    if not m:
        sys.exit("no code section")
    return m.group(1), m.span(1)


PLAIN_HEADER = (
    "; This file is generated by tools/build_native.py from src/Dust-Bowl-real-place-sister.nlogox, src/real-place.nls and\n"
    "; landscape/nls/wind-erosion.nls: it is the plain half of Dust-Bowl-real-place-native.nlogox, and gives the same\n"
    "; numbers as that file in NetLogo, draw for draw. Don't edit it (nor wind-erosion.nls and real-place.nls beside it).\n"
)
plain_code, _ = code_of(plain_model)
native_code, span = code_of(model)
# The `__includes` line is the one thing a block can't change: the files are named in the file's own
# text before blocks are read. Both versions include behavior.nls and real-place-native.nls; the
# plain wind code (wind-erosion.nls) and the plain place code travel inside real-place-native.nls.
plain_code = wrappers.plain_main(plain_code)
# The sister's wind code (landscape/nls) and place code (src/) with this model's arithmetic and wrappers
# (tools/wrappers.py). The two files are wrapped as one text and split again, so each wrapper finds its place once.
SPLIT = "\n;;;; SPLIT\n"
sister_wind = (here.parents[1] / "landscape" / "nls" / "wind-erosion.nls").read_text(encoding="utf-8")
sister_place = (here / "src" / "real-place.nls").read_text(encoding="utf-8")
plain_wind_nls, plain_place_nls = plain_with_wrappers(sister_wind + SPLIT + sister_place).split(SPLIT)
plain_place = plain_wind_nls + plain_place_nls
# The shipped plain model's code section: the same plain half as the native file's (wrappers.plain_main), but with
# the plain model's own include line, since its wind and place code stay in the two files they were in.
plain_ship_code = (
    wrappers.plain_main(code_of(plain_model)[0]).replace(wrappers.DUAL_INCLUDES, wrappers.PLAIN_INCLUDES + PLAIN_HEADER)
)
dual_code = native_blocks.make_dual("landscape", plain_code, native_code)
dual_place = native_blocks.make_dual("landscape", plain_place, place)
dual_model = model[: span[0]] + dual_code + model[span[1] :]

if "--pure-out" in sys.argv:
    # The native model as it was before blocks, for the test that holds the blocks to it.
    pure = pathlib.Path(sys.argv[sys.argv.index("--pure-out") + 1])
    pure.mkdir(parents=True, exist_ok=True)
    (pure / "real-place-native.nls").write_text(place, encoding="utf-8", newline="\n")
    (pure / "Dust-Bowl-real-place-native.nlogox").write_text(model, encoding="utf-8", newline="\n")

# `--dual-out DIR` writes the shipped files there instead (tests/test_dual.py compares them with
# the ones in the folder).
dual_dir = here
if "--dual-out" in sys.argv:
    dual_dir = pathlib.Path(sys.argv[sys.argv.index("--dual-out") + 1])
    dual_dir.mkdir(parents=True, exist_ok=True)
(dual_dir / "real-place-native.nls").write_text(dual_place, encoding="utf-8", newline="\n")
out = dual_dir / "Dust-Bowl-real-place-native.nlogox"
out.write_text(dual_model, encoding="utf-8", newline="\n")
print("wrote", out.name, "and real-place-native.nls (native blocks)")

# The plain model: the native model's plain half written out as its own model (tools/wrappers.py), so that the two files
# cannot drift apart. Its Info, interface and views are the sister's, which are the native file's.
(dual_dir / "wind-erosion.nls").write_text(plain_wind_nls, encoding="utf-8", newline="\n")
(dual_dir / "real-place.nls").write_text(plain_place_nls, encoding="utf-8", newline="\n")
plain_span = code_of(plain_model)[1]
out = dual_dir / "Dust-Bowl-real-place.nlogox"
out.write_text(plain_model[: plain_span[0]] + plain_ship_code + plain_model[plain_span[1] :], encoding="utf-8", newline="\n")
print("wrote", out.name, "with wind-erosion.nls and real-place.nls (the plain half)")
