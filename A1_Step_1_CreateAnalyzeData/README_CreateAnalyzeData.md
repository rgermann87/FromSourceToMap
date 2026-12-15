# 1. Prepare and analyse the data

Before extracting coordinates or building a map, check whether the source texts and place register contain the information needed for the intended visualisation. The aim in this example is to show places mentioned in travel diaries while distinguishing places actually visited from those merely mentioned.

The examples below use the diaries of Jacob I and Niclaus I Bernoulli. Their transcriptions and a prototype edition are already available for this workflow; see the [project overview and source descriptions](../README.md).

*For other projects, adapt the preparation steps, annotation conventions, and selection criteria to your own sources.*

**Required software and tools:**

- Oxygen or another XML editor to inspect and edit the TEI XML files.
- If transcription or preliminary place-name recognition is still needed, tools such as Transkribus, Python scripts, or language models can assist. Named entity recognition (NER) can suggest place references, but identifications and visit classifications must be checked against the source.
- For missing register entries, the tools described in the [place-register guide](A1a_CreatingRegister/README_CreatePlaceRegister.md).

## 1. Assess the source material

First establish what is already available: facsimiles, a transcription, TEI markup, and a place register. If you start with images or unstructured text, prepare and review a transcription before adding place annotations.

For the two Bernoulli travel diaries, I had access to preliminary XML transcriptions prepared by Sulamith Gehr from older typewritten transcriptions. I also had scans of the original diaries for checking the wording.

If no transcription is available, HTR (handwritten text recognition) can assist with handwritten sources, while OCR (optical character recognition) can be used for printed or typewritten text. Either output needs to be reviewed against the source images.

Check that place names are marked consistently as `<rs type="place">` and linked to the correct register entries through their `key` attributes. A historical spelling in the diary and a modern name in the register can refer to the same place. The link should identify the place without replacing the original wording of the transcription.

Where an identified place has no register entry, follow [1.1 Create a place register](A1a_CreatingRegister/README_CreatePlaceRegister.md). Reuse an existing entry for repeated references to the same place. Each occurrence in the diary remains a separate place reference, even when several occurrences share one register key.

## 2. Identify places and record uncertainty

Not every place reference can be identified or assigned reliable coordinates. General descriptions, historical names, and buildings that no longer exist may require additional research. Distinguish identifying a place from locating it precisely enough for the intended map.

The following figures reproduce the counts recorded in the example project's documentation. They are not recalculated here and refer to place occurrences, not unique places or register entries. For another dataset, calculate your own counts and document the counting rules.

| Diary | Place references | Identified references |
|---|---|---|
| Jacob I Bernoulli, travels 1676–1683 | 3006 | 2848 |
| Niclaus I Bernoulli, travels 1705–1719 | 780 | 771 |

The excerpts below illustrate identification problems. English translations are provided for this guide; the original wording and historical spellings are retained.

### Example: a general description rather than a precise location

**Jacob I Bernoulli, Reisebüchlein, 14 March 1680:**

![Diary passage describing the suburbs of Orléans](../B1_images/A2_ExampleFauxbourg.png)

**Original:**

> ...von Orleans verreißt durch die fauxbourg, so fast 1 stund lang

**English translation:**

> ...departed from Orléans through the suburbs, which took almost an hour to pass through.

The reference to the suburbs describes an extended area. Identifying Orléans does not automatically provide a precise point for this part of the journey.

### Example: a named inn

**Niclaus I Bernoulli, Reisebüchlein, 28 August 1705:**

![Diary passage naming the inn 't Wapen van Jerusalem](../B1_images/A1_ExampleWappenJerusalem.png)

**Original:**

> ...logiret in t'Wapen van Jerusalem

**English translation:**

> ...lodged at 't Wapen van Jerusalem.

The text names an inn, but its historical location still needs to be established. A modern place with a similar name is not always sufficient evidence for assigning coordinates.

Keep unresolved references in the source data and document the uncertainty. Do not invent coordinates to make every reference appear on the map. References without usable coordinates can remain in the extracted data even though they cannot be displayed as reliable points.

## 3. Examine whether the coordinates suit the visualisation

The suitability of a coordinate depends on the feature it represents and the question the map is intended to answer. A register can contain a correctly identified region or river whose representative point would be misleading as a travel station.

The example project uses the following categories. Its initial grouping was informed by conventions from the hallernet.org project ([République des Lettres](https://republique-des-lettres.ch/)). The technical values below match the current register-creation script; *adapt this classification to your own sources and research question*.

| Category value | Meaning | Data entry in the example script |
|---|---|---|
| `Gemeinde` | Populated places: municipalities, villages, towns, and cities | Main name entered manually; coordinates and other available metadata retrieved from GeoNames |
| `Gebirge` | Mountains, peaks, and mountain ranges | Manual entry using maps and supporting references |
| `Kontinent_Kulturraum` | Continents and cultural or historical regions, such as Europe or a historical conception of Germany | Manual entry using maps and supporting references |
| `Verwaltungseinheit` | Administrative units, countries, and districts with identifiable territorial boundaries | Manual entry using maps and supporting references |
| `Quelle` | Springs, fountains, and baths, following the project's grouping | Manual entry using maps and supporting references |
| `Gewaesser` | Bodies of water, including lakes, ponds, and rivers | Manual entry using maps and supporting references |
| `Strasse_Uebergang` | Streets, roads, alleys, passes, crossings, and bridges | Manual entry using maps and supporting references |
| `Weiteres` | Other places or sites, including inns and monuments | Manual entry using maps and supporting references |

For populated places, the script reads coordinates, country codes, alternative names, and links from the GeoNames response where available. Review these values in the generated XML. For the remaining categories, information is researched using sources such as maps and Wikipedia and then entered manually. The [place-register guide](A1a_CreatingRegister/README_CreatePlaceRegister.md) explains the fields and entry conventions in detail.

This example uses points rather than boundaries or river geometries. For areas such as lakes, regions, or countries, it uses a representative point, preferably near the centre. For rivers, it usually uses the river's source. These choices simplify data preparation but do not describe the extent of an area, the course of a river, or the location where a traveller crossed it. Historical changes in borders and river courses would require further modelling to represent accurately.

Populated-place coordinates often provide a useful basis for a journey overview, but they still need checking: a settlement's representative point is not necessarily the location of a particular building or stop. Review the references individually and record any exclusions or coordinate choices. A category alone does not establish that a place was visited.

The current extraction script does not filter references by these register categories. If certain features are unsuitable for your intended map, define and apply an explicit selection rule during data preparation or subsequent visualisation. Keep the source references and document the selection so that the resulting map remains understandable.

*The example register currently has no dedicated Wikidata identifiers. These could be added in a later extension of the register and its processing workflow.*

## 4. Distinguish visits from mentions

A place can be identified and located correctly without having been visited by the traveller. Read each reference in context before assigning it to a route. Planned journeys, destinations of correspondence or documents, and comparisons with other places do not by themselves establish a visit.

### Example: a planned excursion that was abandoned

**Jacob I Bernoulli, Reisebüchlein, 24 September 1683:**

![Diary passage describing the abandoned plan to visit Mount Rigi](../B1_images/A3_ExampleRigi.png)

**Original:**

> Wir haben einen man gedingt, der uns folgenden tags solte auf den Riginberg führen, haben es aber wegen eingefallenen Nebels underwegen gelassen.

**English translation:**

> We hired a man who was to lead us up Mount Rigi the following day, but abandoned the plan because fog had set in.

The passage mentions Mount Rigi but does not establish a completed visit. Treating every named place as a travel station would create a misleading route.

### Example: travel passes sent to another place

**Niclaus I Bernoulli, Reisebüchlein, 7 June 1712:**

![Diary passage mentioning travel passes sent to Etlingen](../B1_images/A4_ExamplePass.png)

**Original:**

> Den 7.ten Dachsland, hier haben wir uns über 8 stund auffgehalten, weil mann die päss nach Etlingen zu dem Keyserlichen General schicken müssen, Schreck, Germersheim, übernacht.

**English translation:**

> On the 7th, Dachsland; here we stayed for over eight hours because the travel passes had to be sent to the Imperial general in Etlingen. Schreck, Germersheim, where we stayed overnight.

The stay in Dachsland and the overnight stop in Germersheim describe visits. Etlingen is mentioned as the destination of the travel passes; this passage does not establish that the traveller went there. The word *päss* here refers to travel documents, not mountain passes.

## 5. Encode visits and mentions in the TEI XML

In this example, a non-empty `n` attribute on `<rs type="place">` marks a visited station. Its value records the station number. A reference without a non-empty `n` value is processed as a mention.

This is a project-specific annotation convention. If your XML uses `n` differently, adapt the extraction logic before applying it to your data. Check the annotation manually: an unmarked reference will be classified as a mention by the program even if its context actually describes a visit.

**Methodological context:** [Schöch (2013, section 2)](../D4_Literatur/BIBLIO_README.md#ref-schoech-2013) discusses explicit TEI annotation. Here, visit and mention labels record contextual interpretations. Review them against the diary: the program processes the encoded classification.

![XML place reference with a register key and the station attribute n](../B1_images/A5_ExampleXMLN.png)

The screenshot shows a place reference linked to a register entry through `key`, with `n="694"` marking its station number. These attributes serve different purposes: `key` identifies the place, while `n` classifies this occurrence as a visit and records its station information.

The following simplified XML illustrates the convention. The names, numeric keys, date, and station number are examples to replace with your own data:

```xml
<p xmlns="http://www.tei-c.org/ns/1.0">
    <date when="1700-06-07">7 June 1700</date>
    We stayed in
    <rs type="place" key="place_GEO-123456" n="1">Visited place</rs>
    and discussed a journey to
    <rs type="place" key="place_GEO-654321">Mentioned place</rs>.
</p>
```

The extraction script interprets the markup as follows:

| XML annotation | CSV Relation | CSV Station |
|---|---|---|
| Non-empty `n` attribute | `Aufenthalt` (visit or stay) | Value of `n` |
| No `n` attribute, or an empty value | `Erwähnung` (mention) | Empty |

Use station numbers consistently along the journey. Repeated visits to the same place can share a register key but belong to separate occurrences and stations. Do not use `n="0"` or another non-empty value to mean “not visited”: the script treats any non-empty value as a visit. Route connections follow XML document order; the script does not sort visits by the numeric value of `n`.

The example documentation records the following counts after visit annotation. These figures are retained from the project documentation rather than calculated by this guide:

| Diary | Place references | Identified references | References marked as visits |
|---|---|---|---|
| Jacob I Bernoulli, travels 1676–1683 | 3006 | 2848 | 715 |
| Niclaus I Bernoulli, travels 1705–1719 | 780 | 771 | 681 |

## 6. Check the data before extraction

- Place references use the expected TEI namespace and `<rs type="place">` markup.
- Identified places link to the intended register entries. Each `key` matches the register file's name without `.xml` and the entry's `xml:id`.
- Coordinates and representative-point choices suit the intended map; unresolved identifications and selection decisions are documented.
- Visits and mentions have been reviewed in context, and the `n` annotation follows the convention above.
- Dates are encoded consistently. The current script uses the last `<date>` encountered before a place reference, preferring its `when` attribute, and omits references with no preceding date value. For route generation, dates must be interpretable to the day.
- The traveller has one unambiguous, non-empty identifier in the `key` attribute of `teiHeader/fileDesc/titleStmt/author/persName`, as required by the example extraction script. Adapt this assumption if the author and traveller are different people.

Where possible, assign stable, unique `xml:id` values to individual place occurrences. The extraction script uses them to build reference identifiers; otherwise, it uses positions in document order, which can change when references are inserted or removed.

Continue with [2. Extract the data](../A2_Step_2_ExtractData/README_extractData.md). The combined CSV can include points for both visited and mentioned places, while outgoing route lines are generated only between suitable consecutive visits by the same traveller on the same journey.
