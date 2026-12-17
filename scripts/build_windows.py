import shutil
import subprocess
import sys
from pathlib import Path


def main() -> int:
    root = Path(__file__).resolve().parents[1]
    pyinstaller = shutil.which("pyinstaller")
    if pyinstaller is None:
        print("PyInstaller is not installed. Run: pip install pyinstaller")
        return 1

    command = [
        pyinstaller,
        "--name",
        "Wifuker",
        "--windowed",
        "--add-data",
        f"Wifuker Master Documentation.md{';' if sys.platform == 'win32' else ':'}.",
        str(root / "wifuker_gui.py"),
    ]
    return subprocess.call(command, cwd=root)


if __name__ == "__main__":
    raise SystemExit(main())
