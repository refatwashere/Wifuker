"""Backward-compatible entry point for the Wifuker desktop application."""

from wifuker.main import main


if __name__ == "__main__":
    raise SystemExit(main())
