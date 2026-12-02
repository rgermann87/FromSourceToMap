# %%
# -*- coding: utf-8 -*-

"""
Created on Tue Feb 14 14:49:56 2023

@author: rapha
"""

# -*- coding: utf-8 -*-
"""
Created on Tue Feb 14 14:49:56 2023

@author: rapha
"""

import requests
import xml.etree.ElementTree as ET
import os
import tkinter as tk
from tkinter import ttk, messagebox

print("Orte aufnehmen")

# Hilfsfunktion, um Text zu bereinigen und Zeilenumbrüche/extra Spaces zu entfernen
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
    
# Ortsname abfragen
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

# ---------------------------
# Fall: Gemeinde → GeoNames-Abfrage
# ---------------------------
if ortstyp_1 == "Gemeinde":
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

    # XML in einer Linie erstellen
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

# ---------------------------
# Fall: andere Ortstypen → manuelle Eingabe
# ---------------------------
else:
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


    # ID validieren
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

    # Optionale Eingaben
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

    # XML in einer Linie erstellen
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
