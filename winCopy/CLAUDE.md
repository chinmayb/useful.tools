# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Build

Run on a Windows machine (PowerShell):
```powershell
powershell -ExecutionPolicy Bypass -File .\Build-WinCopy.ps1
```
Installs `ps2exe` from PSGallery if missing, compiles `WinCopy.ps1` → `WinCopy.exe`. `wincopy.ico` is picked up automatically.

## Dev / test without building

```powershell
powershell -ExecutionPolicy Bypass -File .\WinCopy.ps1        # GUI mode
powershell -ExecutionPolicy Bypass -File .\WinCopy.ps1 -Run   # headless copy
```

## Architecture

`WinCopy.ps1` is the entire application — one file, two entry points controlled by `-Run`:

| Entry point | What it does |
|---|---|
| No args (GUI) | Windows Forms UI → writes `winCopy-config.json` → registers Task Scheduler task `WinCopyDailyJob` whose action is `WinCopy.exe -Run` |
| `-Run` (headless) | Reads `winCopy-config.json`, runs `robocopy /MIR /MT:2 /XJ /BYTES`, parses summary, appends one line to `winCopy.log` |

**Runtime state** lives in `%LOCALAPPDATA%\WinCopy\` (never next to the exe), so the exe is UAC-safe anywhere.

**Single-instance guard:** `Invoke-WinCopyRun` acquires a machine-wide named mutex (`Global\WinCopyRunMutex`) before copying. A second concurrent `-Run` (e.g. a scheduled run overlapping a manual "Run Now") logs `skip already-running` and exits 0 instead of starting a second robocopy. This prevents two `/MIR` jobs mirroring into the same destination, which livelock and pin CPU with no progress (and can leave unkillable processes). `/XJ` excludes junction/reparse points so `/MIR` can't recurse forever into cloud-synced (OneDrive) or profile folders.

**Key constants** (top of run-mode section):
- `$MaxLogLines = 500` — log trimmed after every run
- `$MaxErrorLogPerRun = 20` — per-file robocopy errors captured per run

**Log line format:**
```
[timestamp] STATUS files=N skipped=N err=N copied=XGB unchanged=XGB dur=Xs exit=N src=... dst=...
```
`copied=` / `unchanged=` use `/BYTES` output; long `dur=` with small `copied=` means metadata scan overhead, not a re-copy.

**ps2exe / AV note:** the compiled exe gets flagged as a false positive by Windows Defender because it embeds PowerShell. Add a Defender exclusion (`Add-MpPreference -ExclusionPath`) or submit a false-positive report to Microsoft. See README for details.
