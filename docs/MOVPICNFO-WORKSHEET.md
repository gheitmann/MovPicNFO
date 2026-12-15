# MovPicNFO 1.6.0.0 — Port-Worksheet (MediaPortal 1.39)

## Quelle

| | |
|---|---|
| Repo | `github.com/Scrounger/movpicnfo` (Klon `C:\OpenCode\MovPicNFO`), HEAD d14494d "Version 1.6.0.0 compatible with MP 1.6 (.net 4)", letzter Push 2019-03-21 |
| Sprache | VB.NET WinForms (`MovPicToNFO/MovPicNFO.vbproj`), x86, .NET 4.0 |
| Installer | `MPE1/source/MovPicNFO.xmp2` -> 1 Ziel `%Base%\MovPicNFO.exe`, Icon `Graphics\logo.png` |

## Build

1. `app.config` fehlte (MSB3249) -> minimale Runtime-Config angelegt.
2. `build_plugin.py ... x86 AnyCPU`: 0 Fehler (10 Warnungen), `MovPicNFO.exe` 147.968 B, x86, .NET 4.7.2 gegen 1.39-x86-Assemblies. (Der erste x64-Ref-Build lief auch, hatte aber x64-Core.dll neben einer x86-Exe; deshalb x86-Refs.)
3. Kein Plugin: eigenstaendiges WinExe mit Manifest `requireAdministrator` (Start ohne Elevation -> `WinError 740`).

## Laufzeittest

- `smoke_exe.py` ueber `run_elevated.py`: Prozess laeuft, sichtbares Fenster mit Titel `MovPicNFO` (x64-Ref-Build und finaler x86-Ref-Build).
- `mpei_install.py` in `runtime-test-x86`: 2 Dateien geschrieben; Start von `C:\OpenCode\runtime-test-x86\MovPicNFO.exe` -> Fenster `MovPicNFO`.

## Paket

Template aus dem xmp2 (`tools/xmp2_to_template.py`): Version 1.6.0.999, MediaPortal-Dependency 1.4.0.0-1.999 WarnOnly, Exe-Pfad auf `..\build\x86\MovPicNFO.exe`.
MpeIndex `installable=1`, `package.py` -> 2 Dateien, 60.910 B, SHA-256
`723451ee14b223b2a0b35b1beebb2882f060989bfa9b7bb57b19cb1d7c71e5f9`.
