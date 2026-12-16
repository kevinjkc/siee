#!/usr/bin/env python3
"""Legacy entry point for the SIEE engine (canonical name: scripts/siee.py).

For one transition cycle this shim keeps every existing invocation working:
`python scripts/siie.py ...` and `import siie` both land on siee.py beside
this file. When run as a script it executes siee.py with runpy so __file__
(and therefore the bundled-data resolution) is the canonical path; when
imported it re-exports the engine namespace. Remove only after the 2.0.0
migration is proven in installed layouts (docs/38-I, docs/39).
"""
import runpy
from pathlib import Path

_ENGINE = Path(__file__).resolve().parent / "siee.py"

if __name__ == "__main__":
    runpy.run_path(str(_ENGINE), run_name="__main__")
else:
    from siee import *  # noqa: F401,F403,E402
