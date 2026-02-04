import json
import subprocess
import sys
import os

# Controleer of er een map is meegegeven als argument
if len(sys.argv) < 2:
    print("Gebruik: python3 faces-to-exif.py /pad/naar/map")
    sys.exit(1)

map_pad = sys.argv[1]
ini_pad = os.path.join(map_pad, ".tonfotos.ini")

# Controleer of de map en het bestand bestaan
if not os.path.isdir(map_pad):
    print(f"[FOUT] Map bestaat niet: {map_pad}")
    sys.exit(1)

if not os.path.isfile(ini_pad):
    print(f"[FOUT] .tonfotos.ini niet gevonden in: {map_pad}")
    sys.exit(1)

# Laad de JSON-data
with open(ini_pad, "r") as f:
    data = json.load(f)

# Bouw een mapping van persoons-ID naar naam
id_to_name = {}
for entry in data["data"]:
    name = entry["person"]["name"]
    for pid in entry["ids"]:
        id_to_name[pid] = name

# Loop door alle bestanden en verzamel namen en posities per foto
for filename, filedata in data["files"].items():
    filepath = os.path.join(map_pad, filename)
    regions = []
    faces = filedata.get("faces", {})

    for face_id, face_info in faces.items():
        person_id = face_info["v"]["p"]
        if person_id in id_to_name:
            regions.append({
                "name": id_to_name[person_id],
                "x": face_info["v"]["l"],
                "y": face_info["v"]["t"],
                "w": face_info["v"]["w"],
                "h": face_info["v"]["h"],
            })

    if not regions:
        print(f"[OVERGESLAGEN] {filename} — geen bekende gezichten")
        continue

    if not os.path.isfile(filepath):
        print(f"[FOUT] Bestand niet gevonden: {filepath}")
        continue

    # Bouw het exiftool-commando met Region-velden
    names = sorted(set(r["name"] for r in regions))
    cmd = ["exiftool", f"-PersonInImage={', '.join(names)}"]

    for i, region in enumerate(regions):
        # Eerste region zonder +, rest met +=
        op = "=" if i == 0 else "+="
        cmd.append(f"-RegionName{op}{region['name']}")
        cmd.append(f"-RegionType{op}Face")
        cmd.append(f"-RegionAreaUnit{op}normalized")
        cmd.append(f"-RegionAreaX{op}{region['x']:.5f}")
        cmd.append(f"-RegionAreaY{op}{region['y']:.5f}")
        cmd.append(f"-RegionAreaW{op}{region['w']:.5f}")
        cmd.append(f"-RegionAreaH{op}{region['h']:.5f}")

    cmd.append(filepath)

    print(f"[UITVOEREN] {filename} → {', '.join(names)} ({len(regions)} region(s))")

    # Voer het uit
    result = subprocess.run(cmd, capture_output=True, text=True)
    if result.returncode != 0:
        print(f"  [FOUT] {result.stderr.strip()}")
    else:
        print(f"  {result.stdout.strip()}")
        deleteOriginalsCommand = ["exiftool", f"-delete_original!", filepath]
        subprocess.run(deleteOriginalsCommand, capture_output=True, text=True)