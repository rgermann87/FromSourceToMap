# Step 2: Extract Data
Here, a Python script extracts all the necessary information and saves it in a CSV file.


**Required software and tools:**

- Python


## Aufbau des Scripts


### 1. Necessary Libraries
Various Python libraries are required to process the XML files, extract the data, and then export it to CSV.

<details>
<summary>Python code (lines 1–7)</summary>

```python
import xml.etree.ElementTree as ET
import os
import argparse
import re
from pathlib import Path
import csv
from datetime import datetime
```

</details>

### 2. Determine the Entity (Special Cases)
The TEI XML files contain project-specific entities that cannot be easily processed by the XML parser being used. Before the XML file is read, these entities are replaced with appropriate characters or character strings. This step doesn't have to be taken in every project, but it was necessary in this case.

<details>
<summary>Python code (lines 9–35)</summary>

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

    pattern = re.compile(r'&[^\s&;<>]+;')
    text = pattern.sub(
        lambda match: replacements.get(
            match.group(0), match.group(0)
        ),
        text
    )
    return text
```

</details>


### 3. Extract coordinates
The geographic coordinates are retrieved from the location register. The corresponding register file is identified using the respective key. The longitude and latitude values contained therein are then retrieved.

If no register file or coordinates are available, the corresponding fields remain blank.

<details><summary>Python code (lines 37–50)</summary>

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

### 4. Extract location and date information
Location data is extracted from the TEI XML files. All elements of the type `<rs type="place">` are taken into account.

The following information is recorded for each location:

- Date: The most recent date (`<date>`) appearing in the XML document is used.
- Location: The place name specified in the text.
- Key: The key that refers to the corresponding index entry.
- Relation: Distinction between an actual stay and a mere mention.
- Station: If the `n` attribute is present, its value is used as the station number.
- Latitude and Longitude: The geographic coordinates from the location registry.

Where possible, the date is converted from the YYYY-MM-DD format to DD-MM-YYYY.

The extracted information is saved in a list for subsequent CSV export.


<details><summary>Python code (lines 52–97)</summary>

```python
def extract_data(xml_file, register_dir):
    if not os.path.exists(xml_file): return []
    with open(xml_file, 'r', encoding='utf-8') as f:
        content = fix_entities(f.read())
    root = ET.fromstring(content)
    results = []
    current_date = ""
    for elem in root.iter():
        tag = elem.tag.split('}')[-1]
        if tag == "date":
            date_val = elem.get('when')
            current_date = date_val if date_val else "".join(elem.itertext()).strip()
        if tag == "rs" and elem.get('type') == 'place':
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


### 5. Define Default Paths
The `default_paths()` function sets the default directories for input data, the location register, and the CSV output files.

The paths are relative to the location of the Python script. This makes the execution independent of the current working directory.

However, it is assumed that the corresponding directory structure exists.

<details><summary>Python code (100-125)</summary>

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

### 6. Selecting Files via the Console

It's not absolutely necessary, but it might make the task easier to simply enter it in the console window rather than in the code.

<details><summary>Python code (128-152)</summary>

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

### 7. File selection via the graphical user interface

<details><summary>Python code (155-185)</summary>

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
        'CSV ueberschreiben?', f'{output_file} existiert bereits. Ueberschreiben?',
        parent=root, default='no',
    ):
        return None
    return xml_file, Path(register_dir), output_file


```

</details>




### 8. Create a CSV file
The order in which the data should appear in the CSV file.

<details><summary>Python code (188-201)</summary>

```python
def export_csv(xml_file, register_dir, output_file):
    data = extract_data(xml_file, register_dir)
    if not data:
        raise ValueError('Keine Ortsbelege mit Datum gefunden. Keine CSV geschrieben.')
    output_file = Path(output_file)
    if output_file.resolve() == Path(xml_file).resolve():
        raise ValueError('Die Ausgabedatei darf nicht die Eingabedatei sein.')
    output_file.parent.mkdir(parents=True, exist_ok=True)
    columns = ['Datum', 'Ortschaft', 'Key', 'Relation', 'Station', 'Latitude', 'Longitude']
    with output_file.open('w', encoding='utf-8-sig', newline='') as handle:
        writer = csv.DictWriter(handle, fieldnames=columns, delimiter=';', quoting=csv.QUOTE_ALL)
        writer.writeheader()
        writer.writerows(data)
    return len(data)


```

</details>

### 9. Main Function and Program Flow

<details><summary>Python code (204-250)</summary>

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
        message = f'Datei erstellt: {selection[2]}\nAnzahl exportierter Datensaetze: {count}'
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

