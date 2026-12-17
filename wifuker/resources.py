from __future__ import annotations

import sys
from pathlib import Path


def resource_path(relative_path: str) -> Path:
    """Resolve a workspace or PyInstaller-bundled application resource."""
    bundled_root = getattr(sys, "_MEIPASS", None)
    if bundled_root:
        candidate = Path(bundled_root) / relative_path
        if candidate.exists():
            return candidate

    candidates = (
        Path.cwd() / relative_path,
        Path(__file__).resolve().parents[1] / relative_path,
    )
    for candidate in candidates:
        if candidate.exists():
            return candidate
    return candidates[-1]
