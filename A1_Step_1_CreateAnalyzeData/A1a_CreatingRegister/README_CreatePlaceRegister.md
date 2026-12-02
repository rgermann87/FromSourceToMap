# Step 1: Create Registerentry for place


**Required software and tools:**

- Pythonprogram
- GeoNames API and Google Maps or GPS (used for identifying and referencing geographical locations)
- Oxygen or other XML Editor

## Workflow
- Hier sollte der Workflow stehen, genauer als in der Powerpoint Präsentation

## Common rules of place entry
- Allgemeine Regeln notieren.
- Ortsname Modern (allgemeiner gebrauch)
- API-Daten bei populated places, rest manuell:
    - Namensvarianten in Französisch, Englisch und Latein können resp. sollten aufgenommen werden.
    - Koordinaten so genau wie möglich aufnehmen.
        - Punkte, genau möglich.
        - Flächen, entscheiden wo es am besten passt. Faustregel möglichst in der Mitte.
        - Bei Flüssen, wurde entschieden, die Quelle als Koordinatenpunkt zu nehmen.
    - Countries (ISO 3166 alpha-2)
        - Falls eine Gegend über mehrere Grenzen liegt oder die Grenze mehrmals im Laufe der Geschichte verschoben wurde, muss entschieden werden, welches Land genommen wird. Diese Angabe dient eher als grobe Orientierung. Notfalls oder sehr komplkizierten Fällen (Beispiel Europa) kann das Feld leer bleiben. 
    - Wikipediaseite
        - Das dient dazu, eher die Informationen zu ergänzen, resp. bei Unklarheiten einfach auf diese Seite zu verweisen. (genauer beschreiben). Falls möglich englischsprachiger Wikipedia Artikel nehmen (kann aber selbst entschieden werden).
    - Interne Bemerkungen

## Subtypes
- Populated places
    - Except of the name everything will taken by API of geonames (API of geonames).
- Mountains
    - could be a peak or (Gebirgsketten).
- Continents and (Kulturräume).
    - Gegenden, welche nicht klar abgegrenzt werden können (Deutschland im 18. Jhd., Europa, etc.)
- Waters
    - Seen, Teiche und Flüsse.
- Street and Passages
    - Roads, (Gassen), Passages and Bridges.
- (Verwaltungseinheit)
    - klar abgegrenzte Gebiete, welche auf einer Karte klar angegeben werden können, wenn vielleicht auch nicht zeitlich.
- Others
    - Restliche Orte (Gaststätten, Denkmäler, etc.)


## Description of the pythonprogramm

