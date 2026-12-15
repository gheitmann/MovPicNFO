# NOTICE

MovPicNFO for MediaPortal 1.39 is an unofficial community port of the MovPicNFO tool.

## Original project

- Name: MovPicNFO (MovPicToNFO)
- Source: https://github.com/Scrounger/movpicnfo (originally code.google.com/p/movpicnfo)
- Version: 1.6.0.0 (source HEAD d14494d, "Version 1.6.0.0 compatible with MP 1.6 (.net 4)")
- Author: Scrounger
- Forum: https://forum.team-mediaportal.com/threads/movpicnfo-v-1-0-1-1.108725/
- Licence: no licence file in the repository; all rights remain with the author.

## Changes made for this port

1. `MovPicNFO.vbproj` compiled against the MediaPortal 1.39 assemblies (x86),
   target framework .NET Framework 4.7.2.
2. Missing `app.config` (referenced by the project) added as a minimal runtime config.
3. Package generated from `MPE1/source/MovPicNFO.xmp2`: version 1.6.0.999,
   MediaPortal dependency widened to 1.4.0.0 - 1.999 (warning only), the exe path
   points to the new build.

MediaPortal is a trademark of its respective owners. This port is not affiliated
with or endorsed by the MediaPortal team.
