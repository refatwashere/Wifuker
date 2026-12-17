import shutil
import subprocess
import sys
from pathlib import Path


def main() -> int:
    root = Path(__file__).resolve().parents[1]
    pyinstaller = shutil.which("pyinstaller")
    if pyinstaller is None:
        candidate = Path(sys.executable).resolve().parent / "pyinstaller.exe"
        if candidate.exists():
            pyinstaller = str(candidate)
    if pyinstaller is None:
        print("PyInstaller is not installed. Run: pip install pyinstaller")
        return 1

    command = [
        pyinstaller,
        "--name",
        "Wifuker",
        "--windowed",
        "--icon",
        str(root / "resources" / "icon.ico"),
        "--clean",
        "--noconfirm",
        "--add-data",
        f"Wifuker Master Documentation.md{';' if sys.platform == 'win32' else ':'}.",
        "--add-data",
        f"resources{';' if sys.platform == 'win32' else ':'}resources",
        "--add-data",
        f"Samples{';' if sys.platform == 'win32' else ':'}Samples",
        "--add-data",
        f"engines{';' if sys.platform == 'win32' else ':'}engines",
        str(root / "wifuker_gui.py"),
    ]
    return subprocess.call(command, cwd=root)


if __name__ == "__main__":
    raise SystemExit(main())
