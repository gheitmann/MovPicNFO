# -*- coding: utf-8 -*-
"""MovPicNFO: MPE1/source/MovPicNFO.xmp2 -> packaging/template.xml (MpeIndex-Schema)."""
import os
import xml.etree.ElementTree as ET

ROOT = r"C:\OpenCode\MovPicNFO"
SRC = os.path.join(ROOT, "MovPicToNFO", "MPE1", "source", "MovPicNFO.xmp2")
OUT = os.path.join(ROOT, "packaging", "template.xml")
os.makedirs(os.path.dirname(OUT), exist_ok=True)

tree = ET.parse(SRC)
root = tree.getroot()
print("Kinder:", [c.tag for c in root])
for tag in ("ProjectSettings", "PluginDependencies", "IsSkin"):
    el = root.find(tag)
    if el is not None:
        root.remove(el)

ver = root.find("GeneralInfo/Version")
for k, v in zip(("Major", "Minor", "Build", "Revision"), (1, 6, 0, 999)):
    e = ver.find(k)
    if e is None:
        e = ET.SubElement(ver, k)
    e.text = str(v)

v = root.find("Version")
if v is not None:
    v.text = "2.0"

for dep in root.findall("./Dependencies/Items/DependencyItem"):
    if (dep.findtext("Type") or "") == "MediaPortal":
        mv = dep.find("MinVersion")
        for k, val in zip(("Major", "Minor", "Build", "Revision"), (1, 4, 0, 0)):
            mv.find(k).text = str(val)
        xv = dep.find("MaxVersion")
        for k in ("Major", "Minor", "Build", "Revision"):
            xv.find(k).text = "*"
        dep.find("WarnOnly").text = "true"

n = 0
for tag in ("LocalFileName", "Value"):
    for el in root.iter(tag):
        if el.text and "MovPicNFO.exe" in el.text:
            el.text = "..\\build\\x86\\MovPicNFO.exe"
            n += 1
        elif el.text and "logo.png" in el.text:
            el.text = "..\\MovPicToNFO\\Graphics\\logo.png"
            n += 1
print("Pfade ersetzt:", n)

tree.write(OUT, encoding="utf-8", xml_declaration=True)
r2 = ET.parse(OUT).getroot()
print("Gruppen:", [(g.get("Name"), len(g.findall("./Files/Items/FileItem"))) for g in r2.findall("./Groups/Items/GroupItem")])
print("Version:", [c.text for c in r2.find("GeneralInfo/Version")])
