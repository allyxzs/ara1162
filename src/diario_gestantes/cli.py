"""CLI: demo | analyze <file> | grafico [path] | serve | --version [--lang en|pt|es]."""
import json
import sys

from . import __version__
from .core import analyze, chart_svg, demo_text
from .server import serve


def _lang(args):
    if "--lang" in args:
        i = args.index("--lang")
        if i + 1 < len(args) and args[i + 1] in ("en", "pt", "es"):
            return args[i + 1]
    return "en"


def main(argv=None):
    args = list(sys.argv[1:] if argv is None else argv)
    cmd = args[0] if args else "demo"
    if cmd in ("--version", "version"):
        print(f"ara1162 {__version__}")
    elif cmd == "demo":
        sys.stdout.write(demo_text(_lang(args)))
    elif cmd == "analyze":
        if len(args) < 2:
            print("usage: ara1162 analyze exemplo/diario.json", file=sys.stderr)
            return 2
        try:
            with open(args[1], encoding="utf-8") as fh:
                parsed = json.load(fh)
            entries = parsed.get("entries") if isinstance(parsed, dict) else parsed
            print(json.dumps(analyze(entries)))
        except (OSError, ValueError) as exc:
            print(f"error: {exc}", file=sys.stderr)
            return 1
    elif cmd == "grafico":
        svg = chart_svg()
        if len(args) > 1:
            with open(args[1], "w", encoding="utf-8") as fh:
                fh.write(svg)
        else:
            sys.stdout.write(svg)
    elif cmd == "serve":
        serve()
    else:
        print("usage: ara1162 [demo|analyze <file>|grafico [path]|serve|--version] [--lang en|pt|es]",
              file=sys.stderr)
        return 2
    return 0
