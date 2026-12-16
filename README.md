# JARVIX AIM OPTIMIZER — PRO GAMING EDITION V2.0

## Features
- 850 × 850 square black/red gaming interface
- Animated loading progress and subtle moving particle background
- Opens the JARVIX YouTube channel after loading
- Demo password gate: `9233`
- Overview, Aim Lab, BlueStacks and System tabs
- Fade transition on tab changes and button hover/press effects
- Locally saved profile notes, DPI note and FPS preference
- Basic OS and hardware architecture information
- Windows mouse and power settings shortcuts
- BlueStacks launcher for common install folders
- GitHub Actions build of `AimOptimizer.exe`

## Build on GitHub
1. Upload all files and folders to the root of your repository.
2. Make sure `.github/workflows/build.yml` is included.
3. Commit to `main` (or `master`) or open Actions and run the workflow manually.
4. Open the completed workflow run and download the `JARVIX-AimOptimizer-Windows` artifact.
5. Extract the artifact ZIP to get `AimOptimizer.exe`.

## Local run (optional)
```powershell
py -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
pip install -r requirements.txt
python app.py
```

## Notes
- Password `9233` is hard-coded for a local demo and is not secure authentication.
- Profile notes are stored in `%USERPROFILE%\.jarvix_aim_optimizer.json`.
- DPI/FPS selections are notes only; they do not directly change hardware or emulator settings.
- The app does not guarantee headshots and does not modify game files, registry settings, game memory, or emulator configuration.
- It excludes auto-aim, macros, recoil scripts and DLL injection.
