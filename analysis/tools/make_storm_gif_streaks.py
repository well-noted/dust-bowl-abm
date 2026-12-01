"""Make info/dust-storm-run-streaks.gif from a recording of the model made by a run recorder.

    python tools/make_storm_gif_streaks.py RECORDING.gif [OUT.gif]

RECORDING.gif is the recorder's output for seed 1935, show-wind? on, months 70 to 76 (October 1935
to April 1936): 44 frames of the 384 by 384 view. This keeps each frame at its 384 pixels (a 640 pixel version came to 5 MB) and
adds the same label strip as the NetLogo GIF (tools/make_storm_gif.py). Pillow is needed.
"""
import pathlib
import sys

from PIL import Image, ImageDraw, ImageFont, ImageSequence

WIDTH = 384
STRIP = 30
CAPTION = "Rendered by Logos modeling software"


def font(size):
    for f in ("segoeui.ttf", "arial.ttf", "DejaVuSans.ttf"):
        try:
            return ImageFont.truetype(f, size)
        except OSError:
            pass
    return ImageFont.load_default()


def main():
    src = pathlib.Path(sys.argv[1])
    out = pathlib.Path(sys.argv[2]) if len(sys.argv) > 2 else pathlib.Path("info") / "dust-storm-run-streaks.gif"
    f = font(17)
    g = Image.open(src)
    frames, durations = [], []
    for fr in ImageSequence.Iterator(g):
        im = fr.convert("RGB").resize((WIDTH, WIDTH), Image.NEAREST)
        canvas = Image.new("RGB", (WIDTH, WIDTH + STRIP), (255, 255, 255))
        canvas.paste(im, (0, 0))
        ImageDraw.Draw(canvas).text((8, WIDTH + 5), CAPTION, fill=(20, 20, 20), font=f)
        frames.append(canvas)
        durations.append(fr.info.get("duration", 100))
    durations[-1] = 2000
    pal = [x.quantize(colors=32, method=Image.MEDIANCUT, dither=Image.NONE) for x in frames]
    pal[0].save(out, save_all=True, append_images=pal[1:], duration=durations, loop=0, optimize=True, disposal=1)
    print(out, len(frames), "frames", out.stat().st_size, "bytes", frames[0].size)


if __name__ == "__main__":
    main()
