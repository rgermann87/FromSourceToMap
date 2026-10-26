# Project Status
## This project is currently under development.

The repository contains work in progress, including documentation, scripts, and data processing workflows. The content is subject to changes and may not yet be complete.

A public website with further documentation and results is planned.


# Workflow Visualization of Locations from Travel Diaries (Using the Bernoulli Family's Travel Diaries as an Example)
## Short Description
This is a subproject of the Basel Edition of the Bernoulli Correspondence (BEBB). In addition to letters, the edition also includes other texts, among them three travel diaries written by different members of the Bernoulli family.

The aim is to visualise the locations mentioned in these travel diaries on a map, distinguishing between places visited and places merely mentioned.

As part of the DH Lab course at the University of Bern (Autumn Semester 2026), a workflow will be developed and documented.

## Source:
- Jakob I Bernoulli (1655-1683) = [Reisebüchlein von Jakob I Bernoulli](https://www.e-manuscripta.ch/bau/content/titleinfo/3526103)
- Niclaus I Bernoulli (1687-1759) = [Reisebüchlein von Niklaus I Bernoulli](https://www.e-manuscripta.ch/content/titleinfo/4296175)
- Johann II Bernoulli (1710-1790) = Faksimile are not yet available.
  
Further Source (text edition):
- [Basel Edition of the Bernoulli Correspondence – Related Texts](https://bebb.dmi.unibas.ch/exist/apps/bebb/related_texts)

## Examples of Existing Visualisations
Examples of geographical visualisations can already be found in the following digital scholarly editions:
- [Johann Conrad Fischer Edition](https://www.johannconradfischer.com/de/)
- [Alexander von Humboldt – Digital Edition](https://edition-humboldt.de/index.xql?l=de)

# [Step 1 Create and/or Analyze Data](Step_1_CreateAnalyzeData/CreateAnalyzeData.md)
The first step depends on the type and state of the available source material.

## Questions and tasks:
- Is a transcription already available, or does one still need to be created?
- Have the place names already been tagged?
- What information is available in the registers? Do they contain the data required for geographical visualisation?
- Are the existing data suitable for further processing?

Required Programs and Tools:
- Oxygen
- Maybe Transkribus
- Maybe Python
- API from geonames was used for registration of places


# [Step 2 Extract Data](Step_2_ExtractData/extractData.md)
Required questions & steps:
- Decide which data will ultimately be used.
- Create the data for further processing into a list (Excel or, better yet, CSV)
  
Required Programs and Tools:
- Python

# Step 3 Create a Visualization
Required questions & steps:
- Daten in bestimmte Programme (Nodegoat) hochladen

Required Programs and Tools:
- Nodegoat

Beispiel: ![ReisetagebücherPrototyp](images/2026_10_19_ScreenshotNodegoat.png)

# Step 4
Required questions & steps:
- Present the visualization on the website in some way.


## Licence 

The source code in this repository is licensed under the [MIT License](LICENSE).
