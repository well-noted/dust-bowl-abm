"""The 3D view's own words for the Morton County model: comment lines (`; @logos:view3d*`, docs/public-landscape-view.md) that say
how Logos's Landscape tab draws the place (the kinds of land, worn soil, the dust of a storm month, the survey's section lines, the
county's old seat), and the three reporters they use: `land-kind`, a number for each patch's land use, `month-name` and `rain-words`.

NetLogo reads the lines as comments and the reporters change no number, so a model with and without them gives the same results
(crates/logos-cli/tests/hints_are_comments.rs holds the shipped model to that). `add` puts them into a model's text (the sister's code
or the whole model file); tools/build_native.py applies it to both halves of the shipped model, and tests/test_dual.py applies it to the
sister model before comparing, so the two halves stay the sister's code and these words.
"""

OVERLAY_LINE = "; @logos:overlay dust vector wind-x wind-y max=2 speed=9 particles=1.5 color=#c8a165 show=dust-wind?\n"

HINTS = (
    "; The Landscape tab's natural look draws the place from these lines (NetLogo reads them as comments; docs/public-landscape-view.md).\n"
    "; @logos:view3d look=natural edges=sharp relief=14 height=elevation color=land-kind\n"
    '; @logos:view3d-class land-kind 0 "Native prairie grass" #5f8f3e\n'
    '; @logos:view3d-class land-kind 1 "Plowed wheat field" #dcae3c\n'
    '; @logos:view3d-class land-kind 2 "Field going back to grass" #6ec3a0\n'
    '; @logos:view3d-class land-kind 3 "Abandoned land" #56565e\n'
    '; @logos:view3d-class land-kind 4 "Where a family that left had its house" #1c1a1a\n'
    '; @logos:view3d-tint "min (list 1 (6 * (1 - min (list 1 topsoil))))" #fffaf0 "Topsoil blown away (a sixth or more gone): the pale squares"\n'
    '; @logos:view3d-lines section-id #3b4b5a "Section lines: each square is one square mile"\n'
    '; @logos:view3d-haze "min (list 1 (dust-days-this-month / 8))" #b8956a "Dust in the air this month: the whole picture turns amber"\n'
    '; @logos:view3d-place 13800 15490 "Richfield, the county seat in the 1930s"\n'
    '; @logos:view3d-place 400 9700 "Colorado is 10 km west of this edge"\n'
    # Where the world lies, in the meters the places use: 48 patches of 402.336 m (a quarter mile) from the county's corner. The model
    # sets no GIS envelope, so the 3D view takes this one for its places, labels and scale bar.
    '; @logos:view3d-extent 0 19312.128 0 19312.128\n'
    '; @logos:view3d-about "A computer simulation of the Dust Bowl on one Kansas county: in dry years the wind strips the soil from plowed wheat land, and families leave. Pale and brown patches show where the soil is gone; each white house is a farm family. Run the model to watch the years go by; the slider under the picture goes back to earlier months."\n'
    '; @logos:view3d-caption "The shape of the land is today\'s, from U.S. government surveys, so ponds, terraces and roads made since 1935 are not removed. Fields and farms are the model\'s own, not a record of any one farm"\n'
    '; @logos:view3d-show year "Year"\n'
    '; @logos:view3d-show month-name "Month"\n'
    '; @logos:view3d-show rain-words "Rain this month"\n'
    '; @logos:view3d-show dust-days-this-month "Days of dust storm this month"\n'
    '; @logos:view3d-show soil-conservation? "Soil conservation (listing and windbreaks)"\n'
    '; @logos:view3d-scenario soil-conservation? = 1 "With soil conservation and windbreaks"\n'
    '; @logos:view3d-scenario dust-days-this-month >= 8 "A month of heavy dust storms (8 or more days)"\n'
    '; @logos:view3d-scenario dust-days-this-month >= 1 "A few days of dust storm this month"\n'
    '; @logos:view3d-scenario dust-days-this-month <= 0 "No dust storms this month"\n'
    '; @logos:view3d-agents "A house: one farm family (a family that leaves takes its house off the map)"\n'
    '; @logos:view3d-reference "The same ten years with soil conservation" reference/conservation soil-conservation?=true shelterbelts?=true end-with-period?=true steps:120 seed:1935\n'
    '; @logos:view3d-count "farm families still on the land" "count homesteads" "initial-number-homesteads"\n'
)

REPORTERS = (
    "to-report land-kind  ; patch reporter\n"
    "  ; A number for the patch's land use, for the 3D view's key: 0 prairie, 1 wheat, 2 a field going back to grass, 3 abandoned,\n"
    "  ; 4 the patch where a family that left had its house (as the 2D view draws them).\n"
    '  report ifelse-value house-left > 0 [ 4 ] [ position land-use [ "grass" "field" "retired" "abandoned" ] ]\n'
    "end\n\n"
    "to-report rain-words  ; observer reporter\n"
    "  ; This month's rain against what the month usually brings, in inches, as words for the 3D view's title.\n"
    "  report (word precision ((item 0 month-rain) / 25.4) 1 \" in (a usual month has \" precision ((item (month - 1) normal-rain) / 25.4) 1 \" in)\")\n"
    "end\n\n"
    "to-report month-name  ; observer reporter\n"
    "  ; The month this tick is, in words, for the 3D view's title.\n"
    '  report item (month - 1) [ "January" "February" "March" "April" "May" "June" "July" "August" "September" "October" "November" "December" ]\n'
    "end\n\n"
)

REPORTER_ANCHOR = "to-report soil-color  ; patch reporter\n"


def once(text, old, new, what):
    if text.count(old) != 1:
        raise SystemExit(f"{what}: found {text.count(old)} times, expected once:\n{old[:200]}")
    return text.replace(old, new)


def add(text):
    """The text with the 3D view's words after the overlay line and its two reporters before soil-color."""
    if HINTS in text and REPORTERS in text:
        return text  # the plain model carries the words itself
    text = once(text, OVERLAY_LINE, OVERLAY_LINE + HINTS, "the 3D view's hints")
    return once(text, REPORTER_ANCHOR, REPORTERS + REPORTER_ANCHOR, "land-kind and month-name")
