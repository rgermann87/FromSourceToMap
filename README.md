# From Source to Map - Mapping the Bernoulli Itineraries – A Prototype Based on TEI Data from the BEBB

This repository documents a practical workflow for turning place references in historical travel diaries into a geographical visualisation. The aim is to distinguish places actually visited from places merely mentioned in the text.

This workflow and its documentation were developed by **Raphael Germann** as part of the DH Lab course at the University of Bern (Autumn Semester 2026).

The examples draw on the travel-diary subproject of the [Basel Edition of the Bernoulli Correspondence (BEBB)](https://bebb.unibas.ch/). The BEBB is based at the Bernoulli-Euler-Zentrum of the University of Basel.

## Project Status

**This project is under development.** The repository contains example scripts, instructions, and a prototype visualisation. Documentation and results may change as the data and workflow are reviewed.

The examples use project-specific data structures and settings. When applying the workflow to other sources, adapt the file paths, annotation conventions, identifiers, and visualisation settings described in the individual guides.

The documentation website is built with Quarto, including its navigation menu and sidebar. See the [website instructions](https://github.com/rgermann87/FromSourceToMap/blob/main/website/README.md) for local previews and publication on GitHub Pages.

## Historical Sources

The broader BEBB diary subproject includes travel diaries by three members of the Bernoulli family. The worked examples in this guide focus on Jacob I and Niclaus I Bernoulli.

| Traveller | Source |
|---|---|
| Jacob I Bernoulli (1655–1705) | [Reisebüchlein, 1676–1683, on e-manuscripta](https://www.e-manuscripta.ch/bau/content/titleinfo/3526103) |
| Niclaus I Bernoulli (1687–1759) | [Reisebüchlein, 1705–1719, on e-manuscripta](https://www.e-manuscripta.ch/bau/content/titleinfo/4296175) |
| Johann II Bernoulli (1710–1790) | Part of the wider diary project; no facsimile link is provided here. |

Consult the [BEBB platform](https://bebb.unibas.ch/) for the edition and its historical context. The manuscript facsimiles and the edited texts serve different purposes: the facsimiles allow the original wording to be checked, while the workflow processes prepared TEI XML files and their place register.

In this example, older typewritten transcriptions were scanned alongside the original diaries. OCR was applied only to the typewritten pages. The preparation step covers reviewing the text, marking place references, and linking them to register entries.

## Methodological Background

Research literature provides a framework for reflecting on the workflow and its modelling choices.

[Schöch (2013, sections 1–2)](D4_Literatur/BIBLIO_README.md#ref-schoech-2013) treats humanities data as selective representations and discusses annotated TEI texts as “smart data”. The place register and visit annotations in this workflow make selected diary information available for computational processing. A place name alone cannot establish a visit. These annotations therefore require contextual reading, and the dataset captures only particular aspects of the historical sources.

[Craig (2025, pp. 750–751)](D4_Literatur/BIBLIO_README.md#ref-craig-2025) offers a methodological comparison through his mapping of place allusions in early modern drama. He distinguishes place-name forms from geographical locations and describes contextual checking, coordinate assignment, and CSV-based mapping. Here, register keys connect historical spellings to identified places, while separate records preserve individual occurrences. The travel diaries also require a distinction between visits and mentions. Craig's literary corpus and this project's historical travel accounts support different interpretations, even where their data-processing steps are comparable.

[Andrews and van Zundert (2018, especially pp. 28–30)](D4_Literatur/BIBLIO_README.md#ref-andrews-van-zundert-2018) argue that an interface contributes to the scholarly argument through its presentation and functionality. Applied to this map, colour categories and the choice to connect visits influence how readers understand the source. The legend must explain the distinction between visits and mentions, and the documentation must state what the lines represent. Direct connections between recorded stations cannot establish the historical route. Checking the map against diary passages helps reveal misleading classifications or coordinate choices.

### Blind spots and source criticism

[The introduction to the Gedenkbuch edited by Carl Albrecht Bernoulli (1922, pp. 4–5)](D4_Literatur/BIBLIO_README.md#ref-bernoulli-1922) also shows why older research literature needs critical reading. Its racial-essentialist account of mathematical ability and defensive discussion of alleged Jewish ancestry raise questions about the ideological framing of family history. Such framing can carry antisemitic assumptions; its genealogical claims require assessment against documentary evidence.

[Tent (2009, preface, pp. xi–xii)](D4_Literatur/BIBLIO_README.md#ref-tent-2009) draws attention to women's limited visibility in the available historical record. This raises a question for a map based on diaries by two male Bernoulli travellers: whose activities and perspectives are preserved, and whose remain difficult to trace? The current map represents place references; it does not measure women's participation.

[Lang and Suárez Cronauer (2026, especially paragraphs 7–10, 24 and 40–43)](D4_Literatur/BIBLIO_README.md#ref-lang-suarez-cronauer-2026) help distinguish gaps in surviving records from omissions introduced during digitisation, annotation and visualisation. In this workflow, unresolved place identities, missing dates and unsuitable coordinates can limit what is exported or shown. Recording these selections and the contributions of those who prepared the data is part of source criticism.

[Bender et al. (2021, sections 4 and 6)](D4_Literatur/BIBLIO_README.md#ref-bender-2021) discuss training-data bias and the risks of apparently convincing language-model output. Applied to this project, their critique supports checking AI-assisted place identifications against diary passages and independent references. An AI suggestion cannot supply evidence that is missing from the historical record.

These questions connect to [Session 13: Data feminism](https://dhbern.github.io/introduction-to-dh/contents/sessions/13.html) in the Introduction to Digital Humanities course.

Full references and further reading are listed in the [bibliography](D4_Literatur/BIBLIO_README.md).

## Required Software and Inputs

- Diary texts encoded in TEI XML and the corresponding place-register XML files.
- An XML editor, such as Oxygen, to inspect and review the texts and register entries.
- Python 3. The place-register script also requires `requests` and Tkinter. The extraction script uses Python's standard library and offers a console option when Tkinter is unavailable. See the individual guides for setup details.
- A [Nodegoat](https://nodegoat.net/) account with permission to configure the data model, import CSV files, and work with the intended project.

## Workflow

Follow the three steps below in order. A register entry identifies a place; a place reference records one occurrence of that place in a diary. Repeated references remain separate records, even when they share the same register entry or coordinates. The distinction between a visit and a mention belongs to each individual reference.

### [1. Prepare and analyse the data](A1_Step_1_CreateAnalyzeData/README_CreateAnalyzeData.md)

Review the available transcriptions, TEI markup, and place register. Identify missing information and check whether the data support the intended visualisation.

- Check that place names are marked consistently and linked to the correct register entries.
- Review place identifications, coordinates, and dates against the source passages.
- Distinguish visits from mentions using the diary's context and a documented annotation convention.
- Create missing register entries using [1.1 Create a place register](A1_Step_1_CreateAnalyzeData/A1a_CreatingRegister/README_CreatePlaceRegister.md).

In this example, a non-empty `n` attribute on `<rs type="place">` marks a visited station and records its station number. Adapt the extraction logic if your project uses a different convention.

### [2. Extract the data](A2_Step_2_ExtractData/README_extractData.md)

Use [XML_Datenherausziehen.py](A2_Step_2_ExtractData/XML_Datenherausziehen.py) to extract place references and associated route data from a selected diary XML file and its register.

Each run produces one combined CSV. Each data row represents one place reference, with its identifiers, date, and coordinates where available. Suitable visits also receive an outgoing line to the next suitable visit. Mentions have no outgoing route.

Configure the input and output paths before running the script. Then check the exported records, identifiers, dates, and coordinates before importing the CSV into Nodegoat.

### [3. Create a visualisation](A3_Step_3_CreateVisualisation/README_Visualisation.md)

Import the checked CSV into Nodegoat and configure the geographical display. Complete the substeps in this order:

- [3.1 Create the data model](A3_Step_3_CreateVisualisation/A1_NodegoatSubsteps/README_Step1_Model.md) for travellers, individual place references, points, and routes.
- [3.2 Import the CSV](A3_Step_3_CreateVisualisation/A1_NodegoatSubsteps/README_Step2_CSVimport.md), matching the identifiers and fields to the model.
- [3.3 Configure the map](A3_Step_3_CreateVisualisation/A1_NodegoatSubsteps/README_Step3_Visualisation.md), including the scope, route display, colours, and legend.

The example displays both visits and mentions as points where usable coordinates exist, with lines between suitable consecutive visits.

![Prototype Nodegoat map of place references from the Bernoulli travel diaries](B1_images/Step23_Nodegoat_Visualisation5.png)

## Adapting the Example

Before reusing the scripts, check the settings documented in each guide:

- **Paths:** configure the diary, place-register, and output directories. Some original script paths point outside this repository.
- **Register creation:** adapt the GeoNames username, place categories, languages, and identifier conventions.
- **Source markup:** check the TEI structure, register links, date encoding, and rules for marking visits.
- **CSV and Nodegoat:** keep field names, identifiers, category values, and import mappings consistent. The example retains German names in the scripts and data model, explained in the English instructions.

## Interpreting the Result and Further Work

The map depends on the source annotations and coordinate choices. Route lines directly connect recorded stations; they do not reconstruct historical roads or establish the traveller's exact path. Missing or unsuitable data can leave references without a visible point or route, and repeated references can overlap at the same coordinates.

Further work may include checking more passages against the map, improving the documentation of uncertain identifications and coordinate choices, and extending the worked examples to additional diaries.

## Use of Generative AI

This project involved iterative collaboration with generative AI. The extent of assistance varied across the different stages of the workflow.

I developed the original place-register Python script independently over approximately three weeks. I also created the first prototype of the extraction script without AI assistance. Generative AI supported later improvements to both scripts, with more extensive assistance during subsequent revisions of the extraction script.

AI assisted with research into historical places and with parts of place-name recognition. Some suggestions contained incorrect or invented identifications, demonstrating the need to check results against the diary passages and independent reference material.

AI provided substantial assistance with translating, structuring and revising the English documentation, explaining the Python scripts, and implementing and adapting the Quarto website. Further assistance covered presentation wording, speaker notes and layout adjustments. AI also helped assess the relevance of research literature and draft the methodological discussion and references.

I supplied the source material, historical context and project requirements, directed successive revisions, and made the decisions about the intended representation. I remain responsible for interpreting the diaries, verifying code behaviour and scholarly claims, and approving the final documentation and presentation.

The AI tools used in this project were ChatGPT and Codex (OpenAI) and Gemini (Google). Research and place-name recognition involved ChatGPT and Gemini. Programming assistance primarily involved ChatGPT, with occasional use of Gemini for specific questions. ChatGPT and Codex supported the documentation and presentation revisions, while Codex also supported the website implementation.

## Related Digital Editions

For other examples of geographical visualisation in digital scholarly editions, see:

- [Johann Conrad Fischer's travel diaries](https://www.johannconradfischer.com/de/)
- [edition humboldt digital](https://edition-humboldt.de/)

## Licence

Source code, including the Python scripts, website code and code examples in the documentation, is licensed under the [MIT License](LICENSE).

Original documentation text by Raphael Germann in the Markdown and Quarto files and the corresponding rendered website is licensed under the [Creative Commons Attribution 4.0 International License (CC BY 4.0)](https://creativecommons.org/licenses/by/4.0/).

Third-party materials, including institutional logos, manuscript reproductions, quotations and third-party content visible in screenshots, retain their original rights status and applicable terms. They are excluded from these licence grants. Please consult the respective source credits.
