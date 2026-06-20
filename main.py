"""Backward-compatible entry point.

Running ``python main.py ...`` is equivalent to the installed ``crypto-edu``
console script.
"""

from __future__ import annotations

from crypto_edu.cli import main

if __name__ == "__main__":
    raise SystemExit(main())
