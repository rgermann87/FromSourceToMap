# 2. Extract the data

This guide uses the BEBB travel diaries as an example of extracting place references from TEI XML and preparing them for visualisation in Nodegoat. Each run processes one selected XML file as one journey by a single traveller and produces one combined CSV containing place references and associated route data.

Before starting, complete [1. Prepare and analyse the data](../A1_Step_1_CreateAnalyzeData/README_CreateAnalyzeData.md) and, where necessary, [1.1 Create a place register](../A1_Step_1_CreateAnalyzeData/A1a_CreatingRegister/README_CreatePlaceRegister.md). The script expects a UTF-8 diary XML file and a directory of place-register XML files.

**Required software:** Python 3. The script uses Python's standard library; no third-party packages are required. The graphical interface also requires Tkinter. If it is unavailable, use `--console`.

## Adapting the example to your project

The XML structure, entity replacements, directory layout, identifiers, and Nodegoat model shown here belong to the example project. Check them against your own data before running the script. In particular:

- Adapt the input, place-register, and output paths in `default_paths()` (section 5).
- Check the TEI namespace, author metadata, place markup, date handling, and coordinate fields (sections 3–4).
- Check whether the `n` attribute actually identifies a visit in your source. This is a project convention, not a general TEI rule.
- Adjust the Nodegoat model and import mappings to your project.

The code excerpts retain the original script's German column names, values, comments, and interface messages so that they match [XML_Datenherausziehen.py](XML_Datenherausziehen.py). For example, `Aufenthalt` means a visit or stay, and `Erwähnung` means a mention. Renaming these values requires corresponding changes to the extraction logic, route logic, and import mappings. Run the linked script as a whole; the excerpts explain its parts and depend on the other functions and imports.

## Running the script and using the output

1. Adapt the default paths described in section 5.
2. Open a terminal in the directory containing the script and run `python XML_Datenherausziehen.py`. Add `--console` to enter the XML path and CSV filename in the terminal instead of using dialogue windows.
3. Select the diary XML and enter a CSV filename without a directory path. Press Enter in the console, or accept the suggested name in the dialogue, to use `<XML filename without extension>_Nodegoat.csv`. The output directory comes from `default_paths()`; the original configuration uses `Reisetagebuch/CSV_Reisetagebücher` under its calculated repository directory.
4. Check the output path and exported record count in the completion message, then review the CSV as described at the end of this guide. Repeat for each diary XML file.
5. Create the [Nodegoat model](../A3_Step_3_CreateVisualisation/A1_NodegoatSubsteps/README_Step1_Model.md), then follow the [CSV import guide](../A3_Step_3_CreateVisualisation/A1_NodegoatSubsteps/README_Step2_CSVimport.md) to import the file into **Ortsbeleg** (place reference).

Each CSV row represents one occurrence of a place in the diary. Where a visit meets the route requirements, the same row also contains a line to the next visit. Mentions leave all fields for the optional **Verlauf** (route) sub-object empty. To display both visited and mentioned places, map `Datum`, `Latitude`, and `Longitude` to **Verortung** (location). Map the route fields to **Verlauf**. The additional `Punkt_Datum`, `Punkt_Latitude`, and `Punkt_Longitude` columns contain mentions only and are omitted from this import template.

Separate journey-segment files produced previously belong to an earlier workflow. The current example uses the combined structure described here.

## Script structure

> I was introduced to Jupyter Notebook in a short course. Since the Python scripts were already in place, I kept the existing workflow for this project. The code excerpts below explain the [complete script](XML_Datenherausziehen.py), which is run separately in a local Python environment.

### 1. Required libraries

The following Python libraries handle XML parsing, data extraction, identifiers, route geometry, file selection, and CSV export.

<details>
<summary>Python code</summary>

```python
import xml.etree.ElementTree as ET
import os
import argparse
import re
from pathlib import Path
import csv
import json
import math
from datetime import datetime
```

</details>

### 2. Handling XML entities (special cases)

The example TEI XML files contain project-specific entities that the XML parser cannot process directly. Before parsing, `fix_entities()` replaces these with characters or strings.

This step is only needed if your source uses such entities. Review the replacement table against your own source conventions: the example replacements are editorial choices and should not be applied automatically to other data. Entities not listed in the table remain unchanged; unresolved custom entities may still cause a parsing error.

<details>
<summary>Python code</summary>

```python
def fix_entities(text):
    replacements = {
        "&etlig;": "&amp;", "&mm;": "mm", "&ndot;": "", "&j;": "j", "&ae;": "ae",
        "&que;": "que", "&nn;": "nn", "&oe;": "oe", "&nddot;": "", "&agrav;": "à",
        "&am;": "am", "&quote;": "'", "&en;": "en", "&pp;": "pp", "&AE;": "Ae",
        "&ue;": "ue", "&um;": "um", "&klammerauf;": "(", "&ydots;": "ÿ",
        "&par;": "par", "&ahat;": "â", "&per;": "per", "&eacut;": "é",
        "&ograv;": "ò", "&klammerzu;": ")", "&em;": "em", "&us;": "us",
        "&oacut;": "ó", "&tur;": "tur", "&egrav;": "è", "&Agrav;": "À",
        "&an;": "an", "&on;": "on", "&omm;": "omm", "&and;": "and",
        "&pro;": "pro", "&ugrav;": "ù", "&ihat;": "î", "&im;": "im",
        "&est;": "est", "&aacut;": "a", "&NB;": "NB", "&und;": "und",
        "&sse;": "sse", "&ehat;": "ê", "&ver;": "ver", "&OE;": "Oe",
        "&der;": "der", "&uacut;": "ú", "&un;": "un", "&ohat;": "ô",
        "&Etlig;": "Et", "&uhat;": "û", "&ll;": "ll", "&qui;": "qui",
        "&Egrav;": "È", "&omn;": "omn", "&die;": "die", "&con;": "con",
        "&mn;": "mn", "&prae;": "prae", "&Ahat;": "Â", "&qua;": "qua", "&igrav;": "ì",
        "&er;": "er", "&u;": "u", "&U;": "U", "&ber;": "ber",
        "&daß;": "dass", "&Eacut;": "É",


    }
    # Exakte Namen einschliesslich Semikolon; keine Teilersetzungen.
    # XML-Standardentitaeten wie &amp; und &quot; verarbeitet der Parser.
    pattern = re.compile(r'&[^\s&;<>]+;')
    text = pattern.sub(lambda match: replacements.get(match.group(0), match.group(0)), text)
    return text
```

</details>

### 3. Extracting coordinates

The script reads geographic coordinates from the place register. Each place key identifies a register file named `<key>.xml`. The function retrieves latitude and longitude from TEI `geo` elements with the example-specific `decls` values `lat_wgs84_dd` and `lon_wgs84_dd`.

If the place key or register file is missing, the reference can still be exported when it has a date, but its coordinate fields remain blank. Missing coordinate elements also leave empty fields. If the register XML cannot be read or a coordinate element has no text, this function returns no coordinates for the reference. It does not report individual register errors, so an export that completes successfully can still contain missing coordinates.

For another project, adapt the register filename convention and XML queries. Coordinates are expected in WGS84 decimal degrees. This step reads existing register entries; it does not contact GeoNames or look up coordinates online. No register category, such as `Gemeinde`, is used to filter the references.

<details>
<summary>Python code</summary>

```python
def get_geo_coords(place_key, register_dir):
    if not place_key: return None, None
    reg_file = os.path.join(register_dir, f"{place_key}.xml")
    if not os.path.exists(reg_file): return None, None
    try:
        reg_tree = ET.parse(reg_file)
        reg_root = reg_tree.getroot()
        ns = {'tei': 'http://www.tei-c.org/ns/1.0'}
        lon = reg_root.find(".//tei:geo[@decls='lon_wgs84_dd']", ns)
        lat = reg_root.find(".//tei:geo[@decls='lat_wgs84_dd']", ns)
        return (lat.text.strip() if lat is not None else None,
                lon.text.strip() if lon is not None else None)
    except:
        return None, None
```

</details>

### 4. Extracting place and date information

The script processes all `<rs type="place">` elements in the TEI XML. It records the following fields:

- `Datum` (date): the last `<date>` encountered before the place reference during processing. The `when` attribute is used if available; otherwise the date element's text is used. References without a preceding date value are omitted.
- `Ortschaft` (place name): the name as it appears in the text.
- `Key`: the key pointing to the place-register entry.
- `Relation`: a non-empty `n` attribute produces `Aufenthalt` (visit); otherwise the value is `Erwähnung` (mention). This follows the example XML's annotation convention. Any non-empty value, including `n="0"`, counts as a visit; the script does not infer visits from the surrounding text.
- `Station` (station): the value of the `n` attribute, if present.
- `Latitude` and `Longitude`: coordinates from the place register.
- `Person_ID`: the `key` attribute of `teiHeader/fileDesc/titleStmt/author/persName`, repeated in each exported row.
- `Reise_ID` (journey ID): the selected XML filename without `.xml`, shared by all references from that file.
- `Beleg_ID` (reference ID): a unique identifier for a place occurrence, combining `Reise_ID` with an existing `xml:id` or a six-digit position number.

**Methodological context:** [Craig (2025, pp. 750–751)](../D4_Literatur/BIBLIO_README.md#ref-craig-2025) distinguishes place-name forms from geographical locations when preparing textual references for mapping. In this workflow, `Key` connects the wording in `Ortschaft` to a register entry, while `Beleg_ID` identifies each occurrence. Counting exported references therefore answers a different question from counting distinct places. Craig maps literary allusions; the visit category used here requires additional evidence from the diary's context.

#### Identifier rules

`Person_ID` is read from the header's author metadata using the TEI namespace `http://www.tei-c.org/ns/1.0`. In the example data, Jacob's ID is `pers_DE-588-118509950` and Niclaus's is `pers_DE-588-119166895`. These are examples, not values to copy into your own data. Export stops with an error if an author key is missing or different author identifiers occur. The example assumes that this author is the traveller; adapt this logic if your metadata distinguishes authors from travellers.

Each XML file is treated as one journey. For example, Jacob's file produces `Reise_ID` = `S_Reisebuechlein_1676_991170522084805501`. The chosen CSV output filename does not affect this ID. If one file contains several journeys that must be kept separate, split the input or adapt the grouping logic before using the example workflow.

`Beleg_ID` is constructed as follows:

| Place-reference situation | Example Beleg_ID |
|---|---|
| No `xml:id`; first place occurrence in the XML | `S_Reisebuechlein_1676_991170522084805501__beleg_000001` |
| Own `xml:id="ort_basel_1"` | `S_Reisebuechlein_1676_991170522084805501__xmlid_ort_basel_1` |

The position number counts all `<rs type="place">` elements in document order, including references omitted because they have no date. The CSV may therefore start at a higher number or contain gaps. An unchanged XML file produces the same IDs on each export. Inserting or deleting place references shifts subsequent position numbers; an existing `xml:id` remains part of its reference ID. Renaming the XML file changes `Reise_ID` and all associated `Beleg_ID` values. Duplicate reference IDs cause an error.

`Key` identifies a place in the register, whereas `Beleg_ID` identifies a particular occurrence in the diary. Repeated occurrences share a place key but each receive a separate reference ID. Route data stores these reference IDs in `von_Beleg` (from reference) and `nach_Beleg` (to reference).

Where possible, dates are converted from `YYYY-MM-DD` to `DD-MM-YYYY`. Other date strings are retained. The extracted records are stored in a list for CSV export.

For other XML structures, adapt the element and attribute queries. Also check date scope: this example traverses the whole XML document and carries the last encountered date forward rather than determining a date from the enclosing diary entry. Dates in metadata or notes can therefore affect subsequent references. It reads `when` or the date element's text; it does not interpret date ranges from attributes such as `notBefore` and `notAfter`.

All dated place references are retained, including mentions and references without usable coordinates. References with an empty current date are omitted entirely. The CSV row count may therefore differ from the total number of place references recorded in Step 1.

<details>
<summary>Python code</summary>

```python
def extract_data(xml_file, register_dir):
    if not os.path.exists(xml_file): return []
    with open(xml_file, 'r', encoding='utf-8') as f:
        content = fix_entities(f.read())
    root = ET.fromstring(content)
    ns = {'tei': 'http://www.tei-c.org/ns/1.0'}
    authors = root.findall(
        './tei:teiHeader/tei:fileDesc/tei:titleStmt/tei:author/tei:persName', ns
    )
    person_ids = {author.get('key', '').strip() for author in authors}
    if not authors or '' in person_ids:
        raise ValueError('Person_ID fehlt: Im TEI-Header muss author/persName ein nicht leeres key-Attribut besitzen.')
    if len(person_ids) != 1:
        raise ValueError('Mehrere Autorenkennungen im TEI-Header gefunden. Die reisende Person ist nicht eindeutig.')
    person_id = next(iter(person_ids))
    # Ein XML-Dokument bildet eine Reise. Der Name ist unabhaengig vom CSV-Ausgabenamen.
    travel_id = Path(xml_file).stem
    place_number = 0
    seen_record_ids = set()
    results = []
    current_date = ""
    for elem in root.iter():
        tag = elem.tag.split('}')[-1]
        if tag == "date":
            date_val = elem.get('when')
            current_date = date_val if date_val else "".join(elem.itertext()).strip()
        if tag == "rs" and elem.get('type') == 'place':
            # Position aller Ortsnennungen, auch der nicht exportierten.
            # Einfuegungen verschieben diese Nummer. xml:id bleibt dagegen stabil.
            place_number += 1
            xml_id = elem.get('{http://www.w3.org/XML/1998/namespace}id', '').strip()
            if xml_id:
                record_id = f'{travel_id}__xmlid_{xml_id}'
            else:
                record_id = f'{travel_id}__beleg_{place_number:06d}'
            if record_id in seen_record_ids:
                raise ValueError(f'Doppelte Beleg_ID: {record_id}')
            seen_record_ids.add(record_id)
            place_name = "".join(elem.itertext()).strip()
            place_key = elem.get('key', '')

            # n vorhanden = Reisender war vor Ort
            visit_order = elem.get('n')

            if visit_order:
                relation = "Aufenthalt"
            else:
                relation = "Erwähnung"

            lat, lon = get_geo_coords(place_key, register_dir)

            if current_date:
                # Datum umformatieren: YYYY-MM-DD -> DD-MM-YYYY
                formatted_date = current_date
                try:
                    if len(current_date) == 10: # Check für volles Datum
                        dt = datetime.strptime(current_date, '%Y-%m-%d')
                        formatted_date = dt.strftime('%d-%m-%Y')
                except:
                    pass # Behalte Original, falls Format abweicht

                results.append({
                    "Datum": formatted_date,
                    "Person_ID": person_id,
                    "Beleg_ID": record_id,
                    "Reise_ID": travel_id,
                    "Ortschaft": str(place_name),
                    "Key": str(place_key),
                    "Relation": relation,
                    "Station": visit_order if visit_order else "",
                    "Latitude": str(lat).replace(",", ".") if lat else "",
                    "Longitude": str(lon).replace(",", ".") if lon else ""
                })
    return results
```

</details>

### 5. Defining default paths

`default_paths()` defines directories for input XML, the place register, and CSV output. Paths are resolved relative to the Python script, so they do not depend on the terminal's working directory.

**These paths must be adapted to your folder structure.** The code below shows the script's original defaults, which do not currently resolve to the `VisualizationPlaces` root in this tutorial's layout:

- `script_path.parents[2]` selects the script's third ancestor directory and assigns it to `repository`. In the current `A2_Step_2_ExtractData` layout, this is the directory containing `VisualizationPlaces`, rather than `VisualizationPlaces` itself. The tutorial repository root is `script_path.parents[1]`.
- `repository.parent / 'BEBB_Data_WIP' / 'data'` looks for a data repository beside the calculated `repository` directory. With the current defaults, this is one directory higher than a sibling of `VisualizationPlaces`.
- `edited_texts/related_texts` is the suggested initial XML selection directory.
- `register/places` contains the place-register XML files.
- `Reisetagebuch/CSV_Reisetagebücher` is the CSV output directory under the calculated `repository`. With the current defaults, it is outside `VisualizationPlaces`.

For example, if your data repository `BEBB_Data_WIP` is a sibling of `VisualizationPlaces`, set `repository = script_path.parents[1]` and keep the `data_dir` expression. To save CSVs inside the tutorial repository, you could change the third return value to `repository / 'exports'`. This is one possible layout; replace the expressions with paths that match your own data. In particular, the place-register directory must match the destination used in Step 1.1. The two scripts do not synchronise their directory settings automatically.

You can use paths relative to a verified project root or explicit `Path(...)` values. Both console and graphical modes use the configured register and output directories; they do not ask you to select these directories at runtime. The console asks for the XML path directly, while the graphical dialogue starts in the configured input directory or its nearest existing ancestor.

`existing_initial_dir()` finds that existing ancestor. `csv_filename()` validates the output filename and adds `.csv` if needed. The output directory is created during export, but the input XML and register directory must already exist.

<details>
<summary>Python code</summary>

```python
def default_paths(script_path=None):
    """Vorschlaege relativ zum Skript, unabhaengig vom Arbeitsverzeichnis."""
    script_path = Path(script_path or __file__).resolve()
    repository = script_path.parents[2]
    data_dir = repository.parent / 'BEBB_Data_WIP' / 'data'
    return (
        data_dir / 'edited_texts' / 'related_texts',
        data_dir / 'register' / 'places',
        repository / 'Reisetagebuch' / 'CSV_Reisetagebücher',
    )


def existing_initial_dir(path):
    path = Path(path)
    while not path.is_dir() and path != path.parent:
        path = path.parent
    return str(path)


def csv_filename(name, default):
    name = name.strip() or default
    if any(char in name for char in '<>:"/\\|?*') or name in ('.', '..'):
        raise ValueError('Bitte einen Dateinamen ohne Pfad oder Sonderzeichen eingeben.')
    if not name.lower().endswith('.csv'):
        name += '.csv'
    return name
```

</details>

### 6. Selecting files in the console

Run the script with `--console` to enter the diary XML path and CSV filename in the terminal. Relative XML paths are interpreted from the terminal's current working directory. The place-register and output paths still come from `default_paths()`.

If the CSV already exists, the original German prompt asks whether to overwrite it. Enter `j` or `ja` to confirm; any other response cancels the export.

<details>
<summary>Python code</summary>

```python
def choose_console(xml_dir, register_default, output_dir):
    print('XML-Export: XML-Datei und CSV-Dateiname angeben.')

    def ask_path(label, default=None):
        suffix = f' [{default}]' if default is not None else ''
        value = input(f'{label}{suffix}: ').strip().strip('"')
        if not value and default is None:
            raise ValueError('Kein Pfad angegeben. Export abgebrochen.')
        return Path(value).expanduser() if value else Path(default)

    xml_file = ask_path('Pfad zur Tagebuch-XML-Datei')
    if not xml_file.is_file():
        raise ValueError(f'XML-Datei nicht gefunden: {xml_file}')
    register_dir = Path(register_default)
    if not register_dir.is_dir():
        raise ValueError(f'Registerordner nicht gefunden: {register_dir}')
    destination = Path(output_dir)
    name = input(f'CSV-Dateiname [{xml_file.stem}_Nodegoat.csv]: ').strip()
    name = csv_filename(name, f'{xml_file.stem}_Nodegoat.csv')
    output_file = destination / name
    if output_file.exists():
        answer = input(f'{output_file} existiert. Ueberschreiben? [j/N]: ').strip().lower()
        if answer not in ('j', 'ja'):
            return None
    return xml_file, register_dir, output_file
```

</details>

### 7. Selecting files in the graphical interface

Without `--console`, the script uses Tkinter to select the diary XML and ask for the CSV filename. Cancelling either dialogue stops the export. An existing output file requires overwrite confirmation. The example's dialogue labels are in German.

<details>
<summary>Python code</summary>

```python
def choose_gui(root, xml_dir, register_default, output_dir):
    from tkinter import filedialog

    xml_file = filedialog.askopenfilename(
        parent=root, title='Tagebuch-XML auswaehlen',
        initialdir=existing_initial_dir(xml_dir),
        filetypes=[('XML-Dateien', '*.xml'), ('Alle Dateien', '*.*')],
    )
    if not xml_file:
        return None
    xml_file = Path(xml_file)
    register_dir = Path(register_default)
    if not register_dir.is_dir():
        raise ValueError(f'Registerordner nicht gefunden: {register_dir}')
    from tkinter import simpledialog, messagebox

    name = simpledialog.askstring(
        'CSV-Dateiname',
        f'Dateiname fuer den Export nach:\n{output_dir}',
        initialvalue=f'{xml_file.stem}_Nodegoat.csv', parent=root,
    )
    if name is None:
        return None
    name = csv_filename(name, f'{xml_file.stem}_Nodegoat.csv')
    output_file = Path(output_dir) / name
    if output_file.exists() and not messagebox.askyesno(
        'Exportdateien ueberschreiben?', f'{output_file} existiert. Ueberschreiben?',
        parent=root, default='no',
    ):
        return None
    return xml_file, Path(register_dir), output_file
```

</details>

### 8. Creating the CSV file

The CSV uses UTF-8 with a byte order mark (BOM), semicolons as separators, and double quotes around every field. Before writing, `export_csv()` adds route data through `add_routes()`.

The CSV contains 22 columns. The first ten contain the place-reference data; the additional columns are described in section 8a. One combined import template is used for the example Nodegoat model; see the [CSV import guide](../A3_Step_3_CreateVisualisation/A1_NodegoatSubsteps/README_Step2_CSVimport.md) for the mappings.

For your own project, ensure that the CSV field names, date format, separator, and import mappings agree.

<details>
<summary>Python code</summary>

```python
def export_csv(xml_file, register_dir, output_file):
    data = extract_data(xml_file, register_dir)
    if not data:
        raise ValueError('Keine Ortsbelege mit Datum gefunden. Keine CSV geschrieben.')
    data = add_routes(data)
    output_file = Path(output_file)
    if output_file.resolve() == Path(xml_file).resolve():
        raise ValueError('Die Ausgabedatei darf nicht die Eingabedatei sein.')
    output_file.parent.mkdir(parents=True, exist_ok=True)
    columns = ['Datum', 'Ortschaft', 'Key', 'Relation', 'Station', 'Latitude', 'Longitude',
               'Person_ID', 'Beleg_ID', 'Reise_ID', 'Punkt_Datum', 'Punkt_Latitude', 'Punkt_Longitude',
               'Verlauf_Name', 'Abschnitt_ID', 'Reihenfolge', 'von_Beleg', 'nach_Beleg',
               'Datum_Start', 'Datum_Ende', 'Geometrie', 'Verlauf_Hinweis']
    with output_file.open('w', encoding='utf-8-sig', newline='') as handle:
        writer = csv.DictWriter(handle, fieldnames=columns, delimiter=';', quoting=csv.QUOTE_ALL)
        writer.writeheader()
        writer.writerows(data)
    return len(data)
```

</details>

### 8a. Adding route data to the same CSV

`add_routes()` groups visits by `Person_ID` and `Reise_ID` and connects consecutive exported visits in XML/CSV order. Mentions do not become route endpoints. The function does not sort by `Station` or by date, so multiple visits on the same day retain their order in the source. It stores each line on the departure reference's row. `von_Beleg` contains that row's `Beleg_ID`; `nach_Beleg` contains the next visit's ID. `Abschnitt_ID` combines these IDs with the separator `__nach__`.

`Reihenfolge` numbers the possible pairs per traveller and journey. Skipped pairs leave gaps in this sequence.

| Columns | Contents |
|---|---|
| `Datum`, `Latitude`, `Longitude` | Date and point coordinates for visited and mentioned places; mapped to Verortung during import |
| `Punkt_Datum`, `Punkt_Latitude`, `Punkt_Longitude` | Additional fields for mentions only; omitted from the current import template |
| `Verlauf_Name` | Departure and destination place names |
| `Abschnitt_ID` | Connection identifier |
| `Reihenfolge` | Position of the station pair |
| `von_Beleg`, `nach_Beleg` | Departure and destination reference IDs |
| `Datum_Start`, `Datum_Ende` | Route start and end dates, precise to the day |
| `Geometrie` | GeoJSON LineString with coordinates in longitude, latitude order |
| `Verlauf_Hinweis` | Reason for a skipped connection, or a note marking the journey's last visit |

For route creation, coordinates must be finite and within valid longitude and latitude ranges. Dates are read as `DD-MM-YYYY` or `YYYY-MM-DD` and written as `DD-MM-YYYY`. A pair produces no route if coordinates are missing or invalid, both points are identical, dates cannot be interpreted to the day, or the end date precedes the start date. Connections between different points on the same day are allowed. The reason for an omitted connection is recorded in `Verlauf_Hinweis`; the other route fields remain empty. The last visit also receives a note.

These checks control route creation only. The original `Datum`, `Latitude`, and `Longitude` values remain in the CSV, even if they cannot be used for a route. Review them before importing points into Nodegoat.

A visit retained in the CSV with unusable coordinates or dates is not skipped over to connect its neighbours. However, references omitted earlier because they had no date are absent from the route grouping altogether; check these omissions when interpreting the resulting journey.

The diagnostic messages are retained in German:

| Verlauf_Hinweis | Meaning |
|---|---|
| `Koordinaten fehlen oder sind ungueltig` | One or both endpoints have missing, non-numeric, non-finite, or out-of-range coordinates. |
| `Identische Koordinaten` | Both endpoints have identical coordinates. |
| `Datum nicht tagesgenau interpretierbar` | One or both dates cannot be parsed as a full calendar date. |
| `Datum rueckwaerts` | The destination date precedes the departure date. |
| `Letzter Aufenthalt dieser Reise` | This is the last exported visit in the journey and has no outgoing connection. |

For a candidate pair, the first applicable failure reason is recorded in the order shown above. The final visit is marked separately.

The lines directly connect recorded coordinates. They do not reconstruct historical roads or the traveller's exact path. Check whether this representation and the visit ordering suit your research question.

<details>
<summary>Python code</summary>

```python
def add_routes(rows):
    """Eine Zeile je Ortsbeleg, optionale Route ab dieser Station."""
    route_columns = ['Verlauf_Name', 'Abschnitt_ID', 'Reihenfolge', 'von_Beleg',
                     'nach_Beleg', 'Datum_Start', 'Datum_Ende', 'Geometrie', 'Verlauf_Hinweis']
    groups = {}
    ids = [row['Beleg_ID'] for row in rows]
    if len(ids) != len(set(ids)) or any(not value.strip() for value in ids):
        raise ValueError('Beleg_ID muss eindeutig und nicht leer sein.')
    for row in rows:
        row.update(dict.fromkeys(route_columns, ''))
        # Nur Erwaehnungen erhalten Punktdaten fuer das Unterobjekt Verortung.
        # Die originalen Datum/Latitude/Longitude-Spalten bleiben vollstaendig.
        is_mention = row['Relation'] == 'Erwähnung'
        row['Punkt_Datum'] = row['Datum'] if is_mention else ''
        row['Punkt_Latitude'] = row['Latitude'] if is_mention else ''
        row['Punkt_Longitude'] = row['Longitude'] if is_mention else ''
        if row['Relation'] == 'Aufenthalt':
            groups.setdefault((row['Person_ID'], row['Reise_ID']), []).append(row)

    def coordinates(row):
        try:
            lon = float(row['Longitude'].replace(',', '.'))
            lat = float(row['Latitude'].replace(',', '.'))
        except ValueError:
            return None
        if math.isfinite(lon) and math.isfinite(lat) and -180 <= lon <= 180 and -90 <= lat <= 90:
            return [lon, lat]
        return None

    def full_date(value):
        for format_string in ('%d-%m-%Y', '%Y-%m-%d'):
            try:
                return datetime.strptime(value, format_string)
            except ValueError:
                continue
        return None

    # CSV-Reihenfolge entspricht dem XML, auch fuer mehrere Stationen am selben Tag.
    for visits in groups.values():
        if visits:
            visits[-1]['Verlauf_Hinweis'] = 'Letzter Aufenthalt dieser Reise'
        for order, (first_row, last_row) in enumerate(zip(visits, visits[1:]), 1):
            first, last = coordinates(first_row), coordinates(last_row)
            start_date = full_date(first_row['Datum'])
            end_date = full_date(last_row['Datum'])
            reason = ''
            if first is None or last is None:
                reason = 'Koordinaten fehlen oder sind ungueltig'
            elif first == last:
                reason = 'Identische Koordinaten'
            elif start_date is None or end_date is None:
                reason = 'Datum nicht tagesgenau interpretierbar'
            elif end_date < start_date:
                reason = 'Datum rueckwaerts'
            if reason:
                first_row['Verlauf_Hinweis'] = reason
                continue
            first_row.update({
                'Verlauf_Name': f"{first_row['Ortschaft']} -> {last_row['Ortschaft']}",
                'Abschnitt_ID': f"{first_row['Beleg_ID']}__nach__{last_row['Beleg_ID']}",
                'Reihenfolge': order,
                'von_Beleg': first_row['Beleg_ID'],
                'nach_Beleg': last_row['Beleg_ID'],
                'Datum_Start': start_date.strftime('%d-%m-%Y'),
                'Datum_Ende': end_date.strftime('%d-%m-%Y'),
                'Geometrie': json.dumps({'type': 'LineString', 'coordinates': [first, last]}, separators=(',', ':')),
            })
    return rows
```

</details>

### 9. Main function and program flow

`main()` reads the `--console` option, resolves the configured paths, opens the appropriate selection interface, and exports the CSV. It reports completion or errors and closes the graphical interface when finished. If Tkinter is unavailable, the message asks you to restart with `--console`.

The script returns exit code `0` on success or normal cancellation, `1` on an export error, and `130` when interrupted with the keyboard.

<details>
<summary>Python code</summary>

```python
def main():
    parser = argparse.ArgumentParser(description='Ortsbelege aus einer Tagebuch-XML als CSV exportieren.')
    parser.add_argument('--console', action='store_true', help='Pfade in der Konsole statt in Fenstern auswaehlen')
    args = parser.parse_args()
    root = None
    try:
        paths = default_paths()
        if args.console:
            selection = choose_console(*paths)
        else:
            try:
                import tkinter as tk
                root = tk.Tk()
                root.withdraw()
            except (ImportError, RuntimeError) as exc:
                print(f'Dateidialog nicht verfuegbar: {exc}. Bitte mit --console starten.')
                return 1
            except tk.TclError as exc:
                print(f'Dateidialog nicht verfuegbar: {exc}. Bitte mit --console starten.')
                return 1
            selection = choose_gui(root, *paths)
        if selection is None:
            print('Export abgebrochen. Keine CSV geschrieben.')
            return 0
        count = export_csv(*selection)
        message = f'CSV erstellt: {selection[2]}\nAnzahl Ortsbelege: {count}\nPunkt- und Routendaten sind in dieser Datei enthalten.'
        print(message)
        if root is not None:
            from tkinter import messagebox
            messagebox.showinfo('CSV-Export abgeschlossen', message, parent=root)
        return 0
    except (OSError, ValueError, ET.ParseError, EOFError) as exc:
        print(f'Export fehlgeschlagen: {exc}')
        if root is not None:
            from tkinter import messagebox
            messagebox.showerror('CSV-Export fehlgeschlagen', str(exc), parent=root)
        return 1
    except KeyboardInterrupt:
        print('\nExport abgebrochen.')
        return 130
    finally:
        if root is not None:
            root.destroy()


if __name__ == '__main__':
    raise SystemExit(main())
```

</details>

## Check the CSV before import

The completion message reports the output path and number of exported place references. This is the number of CSV data rows, excluding the header; it is not the number of unique places or valid route segments. An export can finish successfully while individual references have no coordinates or outgoing route.

Check a small selection against the diary and register:

- Every row has the expected `Person_ID`, `Reise_ID`, and unique `Beleg_ID`.
- Both visits and mentions have the expected date and coordinates in `Datum`, `Latitude`, and `Longitude`, wherever these are available. Missing or invalid values have been investigated.
- `Relation` and `Station` agree with the source annotation. Mentions have no outgoing route fields; their `Punkt_` fields copy the original date and coordinates.
- For a valid route, `von_Beleg` and `nach_Beleg` identify the intended consecutive visits, and `Geometrie` stores longitude before latitude.
- Final visits and omitted connections have an appropriate `Verlauf_Hinweis`. Check that missing dates have not removed stations needed to interpret the journey.

For the combined map described in the next step, import `Datum`, `Latitude`, and `Longitude` into **Verortung**, and `Datum_Start`, `Datum_Ende`, and `Geometrie` into **Verlauf**. Leave the three `Punkt_` columns unmapped. Continue with [3.1 Create the data model](../A3_Step_3_CreateVisualisation/A1_NodegoatSubsteps/README_Step1_Model.md) and [3.2 Import the CSV](../A3_Step_3_CreateVisualisation/A1_NodegoatSubsteps/README_Step2_CSVimport.md).

## Availability of the project data

As agreed during a brief discussion on 16 December 2026, the CSV files generated for this project will not be published separately. The underlying editorial data are available via the [Basel Edition of the Bernoulli Correspondence (BEBB)](https://bebb.unibas.ch/exist/apps/bebb/home).
