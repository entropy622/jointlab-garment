"""Generate a local fitting lightbox. All views use one similarity per camera."""

import json, argparse, os
from pathlib import Path
from urllib.parse import quote


def matrix(anchors):
    if not anchors:
        return [1, 0, 0, 1, 0, 0]
    # [render-x, render-y, reference-x, reference-y] for each of two landmarks.
    (x, y, u, v), (X, Y, U, V) = anchors
    d = complex(X - x, Y - y)
    if abs(d) == 0 or (u, v) == (U, V):
        raise ValueError("Choose two distinct landmarks.")
    s = complex(U - u, V - v) / d
    t = complex(u, v) - s * complex(x, y)
    return [s.real, s.imag, -s.imag, s.real, t.real, t.imag]


def build(file, output):
    config = json.loads(file.read_text(encoding="utf-8-sig"))
    for view in config["views"]:
        view["matrix"] = matrix(view.get("anchors"))
        for k in ("ref", "old", "new"):
            target = (file.parent / view[k]).resolve(strict=True)
            try:
                view[k] = quote(Path(os.path.relpath(target, output.parent)).as_posix())
            except ValueError:
                view[k] = target.as_uri()
    template = Path(__file__).with_suffix(".html").read_text(encoding="utf-8")
    output.write_text(
        template.replace("@@DATA@@", json.dumps(config).replace("<", r"\u003c")),
        encoding="utf-8",
    )


if __name__ == "__main__":
    arg = argparse.ArgumentParser(description=__doc__)
    arg.add_argument("views", type=Path)
    arg.add_argument("output", type=Path)
    args = arg.parse_args()
    build(args.views.resolve(), args.output.resolve())
