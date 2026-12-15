# MovPicNFO for MediaPortal 1.39

MovPicNFO (MovPicToNFO) is a small standalone Windows tool that reads the Moving
Pictures database of a MediaPortal installation and writes `.nfo` metadata and
artwork files next to the movie files, plus an export of the collection for other
tools. It runs outside MediaPortal and needs administrator rights (manifest).

This repository is an **unofficial port for MediaPortal 1.39** of MovPicNFO 1.6.0.0
(Scrounger, `github.com/Scrounger/movpicnfo`).

## Version and package

| Item | Value |
|---|---|
| Version | **1.6.0.999** (upstream source 1.6.0.0, HEAD d14494d, 2019-03-21) |
| Package | `dist/MovPicNFO-1.6.0.999-MP139.mpe1` - 2 payload files, 60.9 KB |
| Binary | `%Base%\MovPicNFO.exe` - x86, .NET Framework 4.7.2 (upstream project was x86/.NET 4.0) |
| Icon | `Graphics\logo.png` (upstream installer icon) |

`sqlite.dll` (native x86) is not included because MediaPortal 1.39 already ships
it in the base folder; it is copied into the output folder by the project.

## Changes made for the port

- Compiled against the MediaPortal 1.39 x86 assemblies, target framework
  .NET Framework 4.7.2, PlatformTarget x86 (VB.NET project).
- Missing `app.config` (referenced by the project) added.
- Package from `MPE1/source/MovPicNFO.xmp2` via `tools/xmp2_to_template.py`,
  `MpeIndex`, `tools/package.py`: version 1.6.0.999, MediaPortal dependency
  widened from "1.1.6.27644 only" to 1.4.0.0 - 1.999 (warning only), exe path
  updated.

## Verification

| Check | Result |
|---|---|
| Build x86 / x64 against 1.39 | Release build, 0 errors (MSBuild, Build Tools 18) |
| Runtime smoke test (x86 build of the 1.39 refs, started elevated) | process alive, window title `MovPicNFO` |
| Package installed into the 1.39 x86 test client (mpei_install) | `MovPicNFO.exe` 147.968 B in the base folder, started from there: window `MovPicNFO` |

Note: the tool needs administrator rights (as its upstream manifest requests), so
the smoke test was started through the elevated runner.

Origin and licence: see `NOTICE.md`.
