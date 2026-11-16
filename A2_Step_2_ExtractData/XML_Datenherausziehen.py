import xml.etree.ElementTree as ET
import os
import argparse
import re
from pathlib import Path
import csv
import json
import math
from datetime import datetime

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

