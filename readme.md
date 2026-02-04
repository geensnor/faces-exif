# Faces to Exif

Een Pythonscript dat gezichtstagdata van Tonfotos (opgeslagen in `.tonfotos.ini`) omzet naar EXIF-metadata in foto's.

Dit script is voor ongeveer 95% gegenereerd door AI.

## Wat doet dit script?

Het script leest het `.tonfotos.ini` bestand (JSON-formaat) uit een map met foto's en schrijft voor elk herkend gezicht:

- **PersonInImage** — Een lijst van alle personen in de foto
- **Region-velden** — Gedetailleerde metadata per gezicht:
  - `RegionName` — Naam van de persoon
  - `RegionType` — Face
  - `RegionAreaX/Y/W/H` — Positie en afmetingen van het gezicht in de foto (genormaliseerde coördinaten 0-1)
  - `RegionAreaUnit` — normalized

Dit zorgt ervoor dat de gezichtsdata ook beschikbaar is voor andere applicaties, en niet alleen voor Tonfotos.

> Let op! Exiftool slaat de onbewerkte foto's normaliter op door er `_original` achter de bestandsnaam te zetten. Die worden met dit script automatisch weggegooid omdat we geen zin hebben in een vervuilde map met foto's. Nadeel is dat je dus geen foto's mere hebt zonder de nieuwe Exif informatie.

## Vereisten

- **Python 3** (standaard geïnstalleerd op macOS)
- **exiftool** — installeer met Homebrew:
  ```bash
  brew install exiftool
  ```

## Gebruik

```bash
python3 faces-to-exif.py "/pad/naar/map/met/fotos"
```

Het script zoekt automatisch naar `.tonfotos.ini` in dezelfde map.

### Voorbeeld

```bash
python3 faces-to-exif.py ~/Foto's/Vakantie
```

## Output

Het script toont per foto:

- `[UITVOEREN]` — foto wordt verwerkt, met namen en aantal regions
- `[OVERGESLAGEN]` — foto heeft geen herkende gezichten
- `[FOUT]` — bestand niet gevonden of exiftool-fout

## Bestandsstructuur

Het script verwacht deze mapstructuur:

```
/pad/naar/map/
├── .tonfotos.ini
├── IMG_5162.HEIC
├── IMG_5163.HEIC
└── ...
```
