import shutil
import subprocess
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
        "Wifuker Master Documentation.md:.",
        "--add-data",
        "resources:resources",
        "--add-data",
        "Samples:Samples",
        "--add-data",
        "engines:engines",
        str(root / "wifuker_gui.py"),
    ]
    return subprocess.call(command, cwd=root)


if __name__ == "__main__":
    raise SystemExit(main())
