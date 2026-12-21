# 1.1 Create a place register

> **Documentation status**
>
> This page describes an earlier version of the place-register workflow. The BEBB project now uses Wikidata alongside GeoNames as sources of reference data for places, including types other than populated places. The script included here has not yet been updated to incorporate Wikidata, so parts of this guide no longer reflect the current project workflow.

A place register identifies the locations mentioned in the source texts and supplies the coordinates needed for later visualisation. This example uses [1_Aufnahme_Orte_versionDataWIP_1.0.py](1_Aufnahme_Orte_versionDataWIP_1.0.py) to create one XML file per place in the BEBB project.

A register entry describes a place, whereas a place reference describes an occurrence of that place in a diary. Several references can therefore point to the same register entry. Whether a place was visited or merely mentioned is recorded in the diary's markup, not in the register.

**Required software and tools:**

- Python 3 with the `requests` package and Tkinter.
- Internet access for the GeoNames request used for populated places.
- GeoNames and a map service such as Google Maps, or suitable GPS data, to identify locations and check coordinates.
- Oxygen or another XML editor to review and, where necessary, correct the generated entries.

## Adapting the example to your project

The directory structure, German interface labels, place categories, identifier prefixes, and XML fields belong to the example project. Adapt them to your own register conventions. The explanations below describe the script as it currently exists; code excerpts retain its original names and messages.

Before running it, check these settings:

- **Output directory:** both branches calculate `project_root` by moving three directories above the script's folder, then append `data/register/places`. In this repository's current layout, this places the output **outside `VisualizationPlaces`**, under its parent directory. Change the path in both branches to the intended register directory. To use `VisualizationPlaces` itself as the root from the current script folder, move up two levels instead of three. Alternatively, configure an explicit directory for your data repository.
- **GeoNames username:** the request URL contains the fixed value `username=xml`. Replace this with the GeoNames username configured for your own use. The script does not ask for a username at runtime.
- **Languages and categories:** the main name is always written with `xml:lang="de"`; alternative-name fields are provided for English, French, and Latin. Change the language attribute if your main-name convention differs. Keep category names consistent with any later processing.
- **XML stylesheet:** the output refers to `Einzeldaten_test.css`. Adapt or remove this processing instruction if the stylesheet is not part of your project. It affects presentation in an editor, not coordinate extraction.

The place-register directory must also match the directory configured in the [data extraction step](../../A2_Step_2_ExtractData/README_extractData.md).

## Workflow

1. **Identify the place in the source.** Read the surrounding text and distinguish the historical spelling from the location being identified. If the identification is uncertain, record that uncertainty rather than assigning an unsupported location.
2. **Check the existing register.** Reuse an entry for the same place, even if the diary uses a different spelling. The script checks for an existing filename; it does not search for duplicate places stored under other identifiers.
3. **Choose a modern main name and a subtype.** Follow the rules below. For `Gemeinde`, find the corresponding GeoNames entry and its numeric identifier. For the other categories, prepare a manual identifier, coordinates, and supporting information.
4. **Prepare the script.** Adapt the settings above. Install the external dependency with `python -m pip install requests` in the Python environment you will use. Tkinter must also be available; this script has no console-only alternative for selecting a subtype.
5. **Start the program.** Open a terminal in the script's directory and run `python 1_Aufnahme_Orte_versionDataWIP_1.0.py`. Use the equivalent Python launcher for your installation if necessary. Enter the main place name in the terminal, select a subtype in the graphical window, and click **Bestätigen** (Confirm).
6. **Complete the selected branch.** For `Gemeinde`, enter the GeoNames number and optional internal notes and bibliographic information. Country, coordinates, alternative names, and an English Wikipedia link are read from the API response where available. For every other subtype, enter the identifier and descriptive fields manually. Press Enter to leave an optional field blank.
7. **Review the XML.** Open the generated file in your XML editor. Check the identity, category, language labels, coordinates, links, and XML well-formedness. Apply your project's schema validation if available. Replace placeholder links and document editorial decisions before using the entry.
8. **Link the diary reference to the register entry.** Use the entry's `xml:id` as the place reference's `key`. The filename must be the same identifier followed by `.xml`, because the extraction script looks up the register file by that key.

For example, a manually created water entry with the identifier `place_GEW-example` would be linked as follows. The identifier and text here are illustrative:

```xml
<rs type="place" key="place_GEW-example">Place name as written in the diary</rs>
```

The corresponding register file must be named `place_GEW-example.xml`. Repeat the workflow for each new place; the program creates one entry per run.

## Common rules for place entries

### Main name and name variants

Use a modern, commonly used name for the register's main name. Preserve the original spelling in the transcribed diary; the register provides the normalised identification. Add distinguishing information where needed to separate places with the same name.

Include English, French, and Latin name variants where available and useful. For `Gemeinde`, the script retrieves variants from the API response. Other subtypes require manual entry. Check automatically retrieved variants rather than assuming that they all suit your edition. Additional historical spellings or languages can be added in the XML according to your project's conventions.

### Coordinates

Use WGS84 coordinates in decimal degrees. Enter longitude and latitude in their respective fields, with a minus sign where appropriate. For manual entries, the program accepts a decimal comma and converts it to a decimal point.

Choose a point according to the feature being described:

- **Individual sites or point features:** locate the identified feature as precisely as the evidence allows.
- **Areas, including lakes, mountain ranges, and regions:** choose a representative point, preferably near the centre, and explain the choice where it could affect interpretation.
- **Rivers:** this example project usually uses the river's source as its representative point. Document any exceptions. This is an editorial convention; it does not identify where a traveller crossed or followed the river.

A representative point is not a boundary, river course, or exact itinerary. Decide whether such entries are suitable for your later visualisation. If a place cannot be reliably located, leave its coordinates empty and explain the uncertainty in the notes rather than inventing a precise point.

The script's manual numeric check does not enforce geographic ranges or reject all non-finite values. Check that longitude is between -180 and 180 and latitude between -90 and 90, and that both values are finite.

### Country

Use an ISO 3166-1 alpha-2 country code, such as `CH`, as a broad geographical aid. For populated places, the script copies the API response's `countryCode`. For other categories, the code is entered manually and is not validated by the program.

For historical regions or features spanning present-day borders, decide which country assignment is useful for the project and document the decision. This field alone cannot represent historical border changes. Leave it empty where a single country code would be misleading, for example for Europe as a whole.

### Wikipedia

A Wikipedia link helps readers identify the intended place and find general background information, especially where names or locations are ambiguous. Prefer an English-language article where suitable, but use another language if it identifies the place more clearly. Record specific evidence for an identification or coordinate choice in the bibliographic field rather than relying on a general article alone.

For `Gemeinde`, the script selects the first English Wikipedia link found in the API response. If it finds none, it writes the placeholder `http://fakeURL.com`. The manual branch uses the same placeholder when no Wikipedia URL is supplied and always writes a placeholder GeoNames link. These are not source references: replace them with verified links or remove the unused pointers according to your XML conventions.

### Internal notes and bibliography

Use internal notes to explain uncertain identifications, historical names or borders, and the choice of a representative coordinate. Use the bibliographic field for the sources supporting the entry, including map or coordinate sources where relevant. These fields are optional in the script, but should be completed whenever needed to make an editorial decision understandable.

## Subtypes

The following categories are used in the example register. The technical values in the selection window are retained in the `type` attribute of the main `placeName` element. They are project conventions that can be adapted, provided later processing uses the same values.

| Value in the script | Meaning and scope | Data entry | Identifier prefix |
|---|---|---|---|
| `Gemeinde` | Populated places: cities, towns, villages, and municipalities | Main name entered manually; country, coordinates, variants, and links retrieved from GeoNames where available | `place_GEO-` |
| `Gebirge` | Mountains, individual peaks, and mountain ranges | Manual | `place_GEB-` |
| `Kontinent_Kulturraum` | Continents and cultural or historical regions whose extent may be approximate or change over time | Manual | `place_KON-` |
| `Quelle` | Springs, fountains, and baths, following the example project's grouping | Manual | `place_SOU-` |
| `Gewaesser` | Bodies of water, including lakes, ponds, and rivers | Manual | `place_GEW-` |
| `Strasse_Uebergang` | Streets, roads, alleys, passes, crossings, and bridges | Manual | `place_STR-` |
| `Verwaltungseinheit` | Administrative units with identifiable territorial boundaries; specify the historical context where needed | Manual | `place_VER-` |
| `Weiteres` | Other places or sites, such as inns and monuments | Manual | `place_WEI-` |

Distinguish broad cultural or historical regions from administrative units with defined boundaries. Also distinguish a river entry (`Gewaesser`) from an entry specifically describing a spring (`Quelle`). For every category, review whether its representative point supports the research question.

## Description of the Python program

> I was introduced to Jupyter Notebook in a short course. Since the Python scripts were already in place, I kept the existing workflow for this project. The code excerpts below explain the [complete script](1_Aufnahme_Orte_versionDataWIP_1.0.py), which is run separately in a local Python environment.

The script runs from top to bottom. Two helper functions prepare text and check numeric input; a Tkinter dialogue selects the subtype. An `if`/`else` statement then chooses the GeoNames or manual branch. There is no separate `main()` function.

*The following sections use collapsible code excerpts. Excerpts from inside a branch are shown without their outer indentation for readability; they belong to the original program and are not independent scripts.*

### 1. Required libraries

`requests` retrieves the GeoNames response. `xml.etree.ElementTree` parses that response, while `os` handles paths, directory creation, and file checks. Tkinter supplies the subtype selection window, its drop-down list, and warning dialogue. Only `requests` is a third-party package; the other modules belong to Python's standard library, although Tkinter must be available in the installation.

<details>
<summary>Python code</summary>

```python
import requests
import xml.etree.ElementTree as ET
import os
import tkinter as tk
from tkinter import ttk, messagebox
```

</details>

### 2. Cleaning text and checking numeric input

`clean_text()` replaces line breaks and repeated whitespace with single spaces. Empty input becomes an empty string. It is used for names, metadata, and values read from the API.

`is_float()` checks whether a string can be converted to a floating-point number after replacing a decimal comma with a decimal point. It is used for non-empty manual coordinate inputs. It does not check coordinate ranges or whether the resulting number is finite. Text cleaning also does not escape XML special characters.

<details>
<summary>Python code</summary>

```python
def clean_text(text):
    if not text:
        return ""
    return ' '.join(text.replace("\n", " ").replace("\r", " ").split())

# Hilfsfunktion: prüft, ob ein Wert eine Zahl ist
def is_float(value):
    try:
        float(value.replace(",", "."))
        return True
    except ValueError:
        return False
```

</details>

### 3. Entering the main name and selecting a subtype

The terminal asks for the main place name, which is cleaned and stored in `name_1`. The Tkinter window then presents a read-only list of subtypes. `confirm_selection()` copies the selected value to `ortstyp` and closes the window. Confirming without a selection displays a warning; closing the window without confirming ends the program without creating an entry.

The selected value is copied to `ortstyp_1`, which determines the processing branch. The program does not check whether the entered main name is empty, so provide a meaningful name before continuing.

<details>
<summary>Python code</summary>

```python
name = input('Ortsname eingeben: ')
name_1 = clean_text(str(name))

# Ortstyp über Tkinter auswählen
ortstyp = None

def confirm_selection():
    global ortstyp
    selection = combo.get()
    if not selection:
        messagebox.showwarning("Fehler", "Bitte Ortstyp auswählen!")
        return
    ortstyp = selection
    root.destroy()

root = tk.Tk()
root.title("Ortstyp auswählen")
combo = ttk.Combobox(root, state="readonly",
                     values=["Gemeinde", "Gebirge", "Kontinent_Kulturraum", "Quelle",
                             "Gewaesser", "Strasse_Uebergang", "Verwaltungseinheit", "Weiteres"])
combo.pack(padx=20, pady=20)
button = tk.Button(root, text="Bestätigen", command=confirm_selection)
button.pack(pady=10)
root.mainloop()

if ortstyp is None:
    print("❌ Kein Ortstyp ausgewählt!")
    exit()

print("Gewählter Ortstyp:", ortstyp)
ortstyp_1 = ortstyp
```

</details>

### 4. Preparing the GeoNames identifier and output path

Only `Gemeinde` uses the API branch. The entered GeoNames number is used to build the request URL, a link to the GeoNames record, and the local identifier `place_GEO-<number>`. The filename is that identifier plus `.xml`.

The script resolves the output path relative to its own location, creates the directory if needed, and stops if a file with that name already exists. There is no overwrite option. To correct an existing entry, review and edit that file rather than creating a duplicate.

The path code below moves up **three** levels despite the comment referring to two. Adapt this calculation and the equivalent path code in the manual branch as described above. The entered GeoNames number is not validated by the script; use the identifier of the place you have checked.

<details>
<summary>Python code</summary>

```python
GeoNames = input('GeoNames-Nummer eingeben: ')
GeoNames_1 = str(GeoNames)
Geonames_2 = f"http://api.geonames.org/get?geonameId={GeoNames_1}&username=xml"
Geonames_3 = f"https://www.geonames.org/{GeoNames_1}"
Geonames_4 = f"place_GEO-{GeoNames_1}"

filename = Geonames_4 + ".xml"

# Absoluten Projektpfad ermitteln
script_dir = os.path.dirname(os.path.abspath(__file__))
# Zwei Ebenen nach oben → BEBB_Data_WIP
project_root = os.path.abspath(os.path.join(script_dir, "..", "..", ".."))
# Zielordner definieren
directory = os.path.join(project_root, "data", "register", "places")

os.makedirs(directory, exist_ok=True)

if os.path.exists(os.path.join(directory, filename)):
    print("❌ Datei existiert bereits.")
    input("Beliebige Taste drücken um den Prozess zu beenden.")
    exit()
```

</details>

### 5. Retrieving and reading the GeoNames data

`requests.get()` sends the request. If the response evaluates as unsuccessful, the script prints a failure message and stops. Otherwise, `ET.fromstring()` parses the XML response.

The program reads `countryCode`, `lat`, and `lng`, then collects `alternateName` elements marked `en`, `fr`, or `la`. Missing fields remain empty. It selects the first English Wikipedia link found among the `link` entries, or uses the placeholder described above. Internal notes and bibliography are entered in the terminal.

This is a basic response check: it does not verify that an otherwise successful HTTP response actually contains the expected place record. Network exceptions and XML parsing errors are not caught, and the request has no explicit timeout. If the request fails or fields are unexpectedly empty, check the response, identifier, and username before using the output.

<details>
<summary>Python code</summary>

```python
response = requests.get(Geonames_2)
if not response:
    print("❌ GeoNames-Abfrage fehlgeschlagen")
    exit()

# XML parsen
root_xml = ET.fromstring(response.content)
country_1 = clean_text(root_xml.findtext("countryCode", default=""))
breite_1 = clean_text(root_xml.findtext("lat", default=""))
laenge_1 = clean_text(root_xml.findtext("lng", default=""))

englisch_list = [clean_text(e.text) for e in root_xml.findall(".//alternateName[@lang='en']") if e.text]
franz_list = [clean_text(f.text) for f in root_xml.findall(".//alternateName[@lang='fr']") if f.text]
latein_list = [clean_text(l.text) for l in root_xml.findall(".//alternateName[@lang='la']") if l.text]
wiki_url = next(
(clean_text(w.text)
 for w in root_xml.findall(".//alternateName[@lang='link']")
 if w.text and "en.wikipedia.org/wiki/" in w.text),
"http://fakeURL.com"
)
Notes_1 = clean_text(input('Optional: Interne Bemerkungen: '))
Bibl_1 = clean_text(input("Optional: Bibliographische Angaben: "))
```

</details>

### 6. Creating the XML for a populated place

The API branch assembles the entry as one XML string. It combines the manually entered main name with the country and coordinates from GeoNames, alternative names, source links, notes, and bibliography. If several variants are returned for a language, the script joins them with spaces in one `placeName` element; it does not create a separate element for each variant.

The string is written to the output directory as UTF-8. The file contains a standalone `place` element in the TEI namespace, not a complete diary or TEI document. The final prompt waits for Enter before the program ends.

<details>
<summary>Python code</summary>

```python
Linien_a = (
    '<?xml version="1.0" encoding="UTF-8"?>'
    '<?xml-stylesheet type="text/css" href="Einzeldaten_test.css"?>'
    f'<place xml:id="{Geonames_4}" xmlns="http://www.tei-c.org/ns/1.0">'
    f'<placeName xml:lang="de" type="Gemeinde">{name_1}</placeName>'
    f'<location>'
    f'<country>{country_1}</country>'
    f'<geo decls="lon_wgs84_dd">{laenge_1}</geo>'
    f'<geo decls="lat_wgs84_dd">{breite_1}</geo>'
    f'</location>'
    f'<placeName xml:lang="en">{" ".join(englisch_list)}</placeName>'
    f'<placeName xml:lang="fr">{" ".join(franz_list)}</placeName>'
    f'<placeName xml:lang="la">{" ".join(latein_list)}</placeName>'
    f'<ptr target="{wiki_url}" type="wikipedia"/>'
    f'<ptr target="{Geonames_3}" type="geonames"/>'
    f'<note hand="internal">{Notes_1}</note>'
    f'<bibl>{Bibl_1}</bibl>'
    f'</place>'
)

with open(os.path.join(directory, filename), "w", encoding="utf-8") as f:
    f.write(Linien_a)

print("✅ Gemeinde XML erstellt.")
input("Ortschaft Aufgenommen :) ...")
```

</details>

### 7. Preparing the manual branch

All other subtypes use manual entry, even if a corresponding feature also has a GeoNames record. `ortstyp_prefix` maps each category to its identifier prefix. The fallback `UNK-` is used only if an unmapped value reaches this part of the program; it is not a selectable subtype.

The manual branch repeats the output-path calculation and directory creation. Remember to adjust both copies when adapting the script.

<details>
<summary>Python code</summary>

```python
ortstyp_prefix = {
    "Gebirge": "GEB-",
    "Kontinent_Kulturraum": "KON-",
    "Quelle": "SOU-",
    "Gewaesser": "GEW-",
    "Strasse_Uebergang": "STR-",
    "Verwaltungseinheit": "VER-",
    "Weiteres": "WEI-"
}
ortstyp_2 = ortstyp_prefix.get(ortstyp_1, "UNK-")

# Absoluten Projektpfad ermitteln
script_dir = os.path.dirname(os.path.abspath(__file__))
# Drei Ebenen nach oben → BEBB_Data_WIP
project_root = os.path.abspath(os.path.join(script_dir, "..", "..", ".."))
# Zielordner
directory = os.path.join(project_root, "data", "register", "places")
os.makedirs(directory, exist_ok=True)
```

</details>

### 8. Validating the manual identifier

The program asks for an identifier containing six to eight letters. Input is converted to lowercase; digits, spaces, punctuation, and accented letters are rejected. This restriction applies to the entered suffix, not to the complete generated identifier.

For example, the illustrative suffix `example` with subtype `Gewaesser` produces `place_GEW-example` and the filename `place_GEW-example.xml`. Choose an identifier that is unique within your register and keep it stable once other files refer to it. The script checks whether the resulting filename already exists and stops if it does.

<details>
<summary>Python code</summary>

```python
allowed_chars = "abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ"
while True:
    ID = input("ID eingeben (6-8 Buchstaben, keine Umlaute): ").lower()
    if len(ID) < 6 or len(ID) > 8:
        print("❌ Ungültige Länge")
    elif any(c not in allowed_chars for c in ID):
        print("❌ Ungültige Zeichen")
    else:
        break

ID_3 = f"place_{ortstyp_2}{ID}"
filename_1 = ID_3 + ".xml"
if os.path.exists(os.path.join(directory, filename_1)):
    print("❌ Datei existiert bereits")
    input("Beliebige Taste drücken um den Prozess zu beenden.")
    exit()
```

</details>

### 9. Entering coordinates and descriptive information manually

The manual branch asks for a country code, longitude, latitude, Wikipedia URL, English, French, and Latin names, internal notes, and bibliography. Blank coordinates are accepted. A non-empty coordinate that fails `is_float()` ends the program; it does not reopen the prompt. Decimal commas are replaced with decimal points before writing.

Follow the coordinate and reference conventions above. The program does not validate country codes or URLs and does not check geographic coordinate ranges. If no Wikipedia URL is entered, it inserts the placeholder `http://fakeURL.com`.

<details>
<summary>Python code</summary>

```python
Land_1 = clean_text(input("Optional: Landeskürzel (ISO 3166 Alpha-2): "))
Laengengrad = clean_text(input("Koordinaten Längengrad: "))
Breitengrad = clean_text(input("Koordinaten Breitengrad: "))
# 🔎 Validierung
if Laengengrad and not is_float(Laengengrad):
    print("❌ Ungültiger Längengrad")
    exit()

if Breitengrad and not is_float(Breitengrad):
    print("❌ Ungültiger Breitengrad")
    exit()

# Optional: Komma → Punkt für XML
Laengengrad = Laengengrad.replace(",", ".")
Breitengrad = Breitengrad.replace(",", ".")

Wikipedia_1 = clean_text(input("Optional: Wikipediaseite: ")) or "http://fakeURL.com"
Englisch_2 = clean_text(input("Optional: Englische Bezeichnung: "))
Französisch_2 = clean_text(input("Optional: Französische Bezeichnung: "))
Latein_2 = clean_text(input("Optional: Lateinische Bezeichnung: "))
Notes_2 = clean_text(input("Optional: Interne Bemerkungen: "))
Bibl_2 = clean_text(input("Optional: Bibliographische Angaben: "))
```

</details>

### 10. Creating the XML for a manually entered place

The manual branch uses the same basic XML structure as the API branch. It writes the selected subtype into the main name's `type` attribute and uses the manually entered country, coordinates, alternative names, notes, and bibliography. Its GeoNames pointer is always a placeholder, because this branch does not ask for a GeoNames identifier.

The file is written as UTF-8 on a single line. Review it in your XML editor; formatting it across multiple lines can make subsequent editing easier.

Both branches create XML through string interpolation rather than an XML serializer. Characters such as an ampersand in a name or note are not escaped automatically and can make the output malformed. Correct such characters using XML escaping, for example `&amp;` for a literal ampersand, and check well-formedness before using the entry.

<details>
<summary>Python code</summary>

```python
Linien_a = (
    '<?xml version="1.0" encoding="UTF-8"?>'
    '<?xml-stylesheet type="text/css" href="Einzeldaten_test.css"?>'
    f'<place xml:id="{ID_3}" xmlns="http://www.tei-c.org/ns/1.0">'
    f'<placeName xml:lang="de" type="{ortstyp_1}">{name_1}</placeName>'
    f'<location>'
    f'<country>{Land_1}</country>'
    f'<geo decls="lon_wgs84_dd">{Laengengrad}</geo>'
    f'<geo decls="lat_wgs84_dd">{Breitengrad}</geo>'
    f'</location>'
    f'<placeName xml:lang="en">{Englisch_2}</placeName>'
    f'<placeName xml:lang="fr">{Französisch_2}</placeName>'
    f'<placeName xml:lang="la">{Latein_2}</placeName>'
    f'<ptr target="{Wikipedia_1}" type="wikipedia"/>'
    f'<ptr target="http://fakeURL.com" type="geonames"/>'
    f'<note hand="internal">{Notes_2}</note>'
    f'<bibl>{Bibl_2}</bibl>'
    f'</place>'
)

with open(os.path.join(directory, filename_1), "w", encoding="utf-8") as f:
    f.write(Linien_a)

print("✅ XML für Ortstyp erstellt.")
input("Ortschaft Aufgenommen :) ...")
```

</details>

## Generated fields and checks before extraction

| XML element or attribute | Contents |
|---|---|
| `place/@xml:id` | Stable identifier of the place; must match the filename without `.xml` |
| Main `placeName` | Modern main name, with language and category attributes |
| `location/country` | Country code, if supplied or returned by the API |
| `geo[@decls='lon_wgs84_dd']` | Longitude in WGS84 decimal degrees |
| `geo[@decls='lat_wgs84_dd']` | Latitude in WGS84 decimal degrees |
| Additional `placeName` elements | English, French, and Latin names, if available |
| `ptr` elements | Wikipedia and GeoNames links; review placeholder values |
| `note[@hand='internal']` | Internal editorial notes |
| `bibl` | Bibliographic information supporting the entry |

Before proceeding, check that the place is correctly identified, the filename and `xml:id` match the diary's `key`, the coordinates are suitable for the intended map, placeholder links have been resolved, and the XML is well formed. Creating a register entry does not update the diary automatically.

The [next extraction step](../../A2_Step_2_ExtractData/README_extractData.md) uses the diary's place key to find `<key>.xml` in the configured register directory and reads the two coordinate fields using their `decls` values. Preserve these field conventions or adapt the extraction queries at the same time.
