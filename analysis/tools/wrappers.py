"""The two wrappers that kept the Dust Bowl model's random stream where the sister model's
setup leaves it (history: the tools that used them, build_native.py and tests/test_dual.py, are retired).

`ask patches` shuffles the patches and so draws random numbers. The native engine's calls draw
none, and the plain model's wind code draws its own, different number. So that the native half
and the plain half (which NetLogo runs) leave the generator in the same place, and the numbers
the model goes on to draw (farms, storms, decisions) are the same in both, each half runs
`read-place` and each spell of wind with local randomness, which puts the generator back as it
was. Neither half takes anything from the model's own stream there. (The sister model,
Dust-Bowl-real-place.nlogox, is not wrapped: its results stand as the D5 table has them.)
"""

READ_PLACE_WRAPPER = (
    "to read-place  ; observer procedure\n"
    "  ; The asks below shuffle the patches and so draw random numbers; with local randomness the\n"
    "  ; stream is left where the plain model's read-place (which draws none) leaves it.\n"
    "  with-local-randomness [ read-place-body ]\n"
    "end\n\n"
    "to read-place-body  ; observer procedure\n"
)
WIND_WRAPPER = (
    "to wind-erosion [ days speed bins spread rose ]  ; observer procedure\n"
    "  ; The plain model's wind code draws random numbers (each `ask patches` shuffles); this one\n"
    "  ; needs none, and with local randomness it takes none from the model's own stream.\n"
    "  with-local-randomness [ wind-erosion-spell days speed bins spread rose ]\n"
    "end\n\n"
    "to wind-erosion-spell [ days speed bins spread rose ]  ; observer procedure\n"
)
# The same for the plain wind code, whose procedure takes the list of bins and no spread.
PLAIN_WIND_WRAPPER = (
    "to wind-erosion [ days speed bins rose ]  ; observer procedure\n"
    "  ; Each `ask patches` below shuffles the patches and so draws random numbers; with local\n"
    "  ; randomness the spell takes none from the model's own stream, as the native version's\n"
    "  ; wind-step takes none, so the two halves of this model draw the same numbers afterwards.\n"
    "  if days <= 0 or speed <= 0 [ stop ]\n"
    "  ; The data's shares are rounded to five decimals and sum to 0.99999 or 1.00001; the native\n"
    "  ; version's extension wants a rose that sums to 1, so it takes each share over their sum.\n"
    "  ; This half does the same, so that both sweep with the same shares.\n"
    "  set rose map [ share -> share / sum rose ] rose\n"
    "  with-local-randomness [ wind-erosion-spell days speed bins rose ]\n"
    "end\n\n"
    "to wind-erosion-spell [ days speed bins rose ]  ; observer procedure\n"
)

READ_PLACE_HEAD = "to read-place  ; observer procedure\n"
WIND_HEAD = "to wind-erosion [ days speed bins spread rose ]  ; observer procedure\n"
PLAIN_WIND_HEAD = "to wind-erosion [ days speed bins rose ]  ; observer procedure\n"


def plain_with_wrappers(plain_place):
    """The plain place and wind code with the two wrappers."""
    for head, wrapper in ((READ_PLACE_HEAD, READ_PLACE_WRAPPER), (PLAIN_WIND_HEAD, PLAIN_WIND_WRAPPER)):
        if plain_place.count(head) != 1:
            raise SystemExit(f"{head.strip()}: found {plain_place.count(head)} times, expected once")
        plain_place = plain_place.replace(head, wrapper)
    return plain_place


# The plain wind code adds each sweep's account to the model's running `wind-account`; the native
# step gives one account for the whole spell, which the model adds once. Floating-point addition
# isn't associative, so the plain half sums the spell's sweeps first and adds that, as the native
# step does (it adds each sweep's account to the spell's), and the two accounts agree to the bit.
SWEEP_ACCOUNT = "        set wind-account (map + wind-account part)\n"
SPELL_STOP = "  if days <= 0 or speed <= 0 [ stop ]\n"
SPELL_END = "    ]\n  ]\nend\n\nto-report month-temperature"
_plain_with_wrappers = plain_with_wrappers


def plain_with_wrappers(plain_place):  # noqa: F811
    for old, new in (
        (SPELL_STOP, SPELL_STOP + "  let spell-account n-values 6 [ 0 ]\n"),
        (SWEEP_ACCOUNT, "        set spell-account (map + spell-account part)\n"),
        (SPELL_END, "    ]\n  ]\n  set wind-account (map + wind-account spell-account)\nend\n\nto-report month-temperature"),
        # The native step is given the spell's rain and takes a period's share of it by
        # multiplying by the period's share of the days; the same arithmetic here.
        (
            "(item 0 rain * nd / 30) (item 1 rain * nd / 30)",
            "((item 0 rain * days / 30) * (nd / days)) ((item 1 rain * days / 30) * (nd / days))",
        ),
    ):
        if plain_place.count(old) != 1:
            raise SystemExit(f"{old.strip()}: found {plain_place.count(old)} times, expected once")
        plain_place = plain_place.replace(old, new)
    return _plain_with_wrappers(plain_place)


# The native step takes a power as exp (y ln x) (logos-landscape's `raise`), which gives the same
# bits on every machine, and NetLogo's `^` takes the platform's pow, which can differ in the
# last place. The plain half writes the same powers as exp (y ln x), so that the two halves'
# arithmetic is the same operation for operation. (The bases are all positive there.)
POWERS = [
    (
        "let lw-most (2.41 * 0.934 / 1.86) ^ (1 / (1 - 0.934))",
        "let lw-most exp ((1 / (1 - 0.934)) * ln (2.41 * 0.934 / 1.86))",
    ),
    ("[ lw-krm ^ 0.934 ]", "[ exp (0.934 * ln lw-krm) ]"),
    ("[ lw-standing ^ 0.6413 ]", "[ exp (0.6413 * ln lw-standing) ]"),
    ("[ lw-cc ^ 0.7366 ]", "[ exp (0.7366 * ln lw-cc) ]"),
    ("[ 150.71 * lw-x ^ -0.3711 ]", "[ 150.71 * exp (-0.3711 * ln lw-x) ]"),
    (
        "(exp (0 - (lw-od ^ 0.423) * lw-distance-in-heights ^ -1.098))",
        "(exp (0 - (exp (0.423 * ln lw-od)) * (exp (-1.098 * ln lw-distance-in-heights))))",
    ),
    (
        "report sqrt (2 * pi) * lw-t ^ (lw-y + 0.5) * exp (0 - lw-t) * lw-a",
        "report sqrt (2 * pi) * exp ((lw-y + 0.5) * ln lw-t) * exp (0 - lw-t) * lw-a",
    ),
    (
        "(0 - ln (1 - (lw-i + 0.5) / lw-bins)) ^ (1 / lw-k-shape)",
        "exp ((1 / lw-k-shape) * ln (0 - ln (1 - (lw-i + 0.5) / lw-bins)))",
    ),
    (
        "let lw-scale (lw-cube / (lw-cubes / lw-bins)) ^ (1 / 3)",
        "let lw-scale exp ((1 / 3) * ln (lw-cube / (lw-cubes / lw-bins)))",
    ),
    # Rust adds the coefficient's index to y once: y + (i + 1).
    ("/ (lw-y + lw-i + 1) ]", "/ (lw-y + (lw-i + 1)) ]"),
]
_with_powers = plain_with_wrappers


def plain_with_wrappers(plain_place):  # noqa: F811
    for old, new in POWERS:
        if plain_place.count(old) != 1:
            raise SystemExit(f"{old}: found {plain_place.count(old)} times, expected once")
        plain_place = plain_place.replace(old, new)
    return _with_powers(plain_place)


# What a patch loses, gains and sends up as dust in a spell: the plain wind code adds each sweep's
# share straight to the model's `wind-loss`, `wind-deposit` and `wind-dust`, which already hold
# what earlier spells took since the last settling; the native step adds up the spell first
# (starting from 0) and the model adds that once. Floating-point addition isn't associative, so
# the plain half adds up the spell in w-loss, w-deposit and w-dust (patch variables both halves
# declare) and adds that once at the end, as the native half does.
SPELL = [
    (
        "    set wind-avail topsoil * soil-mass\n    set soil-ef",
        "    set wind-avail topsoil * soil-mass\n    set w-loss 0\n    set w-deposit 0\n    set w-dust 0\n    set soil-ef",
    ),
    (
        "[ [ taken blown ] -> set wind-loss wind-loss + taken set wind-dust wind-dust + blown set wind-avail wind-avail - taken ]",
        "[ [ taken blown ] -> set w-loss w-loss + taken set w-dust w-dust + blown set wind-avail wind-avail - taken ]",
    ),
    (
        "[ [ laid ] -> set wind-deposit wind-deposit + laid set wind-avail wind-avail + laid ]",
        "[ [ laid ] -> set w-deposit w-deposit + laid set wind-avail wind-avail + laid ]",
    ),
    (
        "  set wind-account (map + wind-account spell-account)\nend",
        "  set wind-account (map + wind-account spell-account)\n"
        "  ask patches [\n"
        "    set wind-loss wind-loss + w-loss\n"
        "    set wind-dust wind-dust + w-dust\n"
        "    set wind-deposit wind-deposit + w-deposit\n"
        "  ]\nend",
    ),
]
_with_spell = plain_with_wrappers


def plain_with_wrappers(plain_place):  # noqa: F811
    plain_place = _with_spell(plain_place)
    for old, new in SPELL:
        if plain_place.count(old) != 1:
            raise SystemExit(f"{old[:60]}: found {plain_place.count(old)} times, expected once")
        plain_place = plain_place.replace(old, new)
    return plain_place


# The sister's code section as the dual model's plain half has it: the include line both halves
# share (a block can't change which files are included), and the patch variables the spell is
# totalled in.
PLAIN_INCLUDES = '__includes [ "behavior.nls" "wind-erosion.nls" "real-place.nls" ]\n'
DUAL_INCLUDES = '__includes [ "behavior.nls" "real-place-native.nls" ]\n'
WIND_VARIABLES = (
    "  wind-loss wind-deposit wind-dust  ; what the wind took, laid down and lifted as dust since the last settling, kg/m2\n"
)


def plain_main(code):
    for old, new in (
        (PLAIN_INCLUDES, DUAL_INCLUDES),
        (
            WIND_VARIABLES,
            WIND_VARIABLES
            + "  w-loss w-deposit w-dust           ; what one spell took, laid down and lifted as dust, kg/m2 (added to the three above when it ends)\n",
        ),
    ):
        if code.count(old) != 1:
            raise SystemExit(f"{old.strip()[:60]}: found {code.count(old)} times, expected once")
        code = code.replace(old, new)
    return code
