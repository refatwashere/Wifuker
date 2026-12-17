# Wifuker Visual Resources

This directory contains the application-owned visual assets used by the desktop interface.

## Files

| File | Purpose | Recommended Use |
|---|---|---|
| `icon.png` | High-resolution application icon | Window icon and future artwork exports |
| `icon.ico` | Windows application icon | Windows executable and window icon |
| `splash.png` | Primary portrait splash screen | Application startup |
| `splash.jpeg` | JPEG variant of the splash artwork | Alternate image formats |
| `background.jpeg` | Wide dark network-security background | Main-window backdrop |
| `style.qss` | Qt Style Sheet | Application widgets and dark theme |

## Implementation

- `wifuker/resources.py` resolves resources from source mode and PyInstaller bundle mode.
- `wifuker/main.py` shows `splash.png` during startup and uses `icon.ico` or `icon.png` for window identity.
- `wifuker/main_window.py` applies `style.qss` and paints `background.jpeg` beneath the operational interface.
- Build scripts include this directory in Linux and Windows bundles.

## Asset Guidance

- Preserve the original files for redistribution quality.
- Keep text and logos legible at 1x and 2x display scaling.
- Avoid changing splash dimensions without testing on smaller displays.
- Confirm source, license, or generated-artwork rights before commercial redistribution.
