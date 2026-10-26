## Project Status
# This project is currently under development.

The repository contains work in progress, including documentation, scripts, and data processing workflows. The content is subject to changes and may not yet be complete.

A public website with further documentation and results is planned.

# Licence and Usage

All rights reserved unless otherwise stated.

The materials in this repository are currently provided for documentation and review purposes. Reuse, modification, and redistribution require prior permission from the author.

A suitable open licence may be added when the project is officially published.

## Workflow Visualization of Locations from Travel Diaries (Using the Bernoulli Family's Travel Diaries as an Example)
# Short Description
This is a subproject of the Basel Edition of the Bernoulli Correspondence (BEBB); in addition to the letters, it also includes other texts—among them three travel diaries by various members of the Bernoulli family.
These reports are to be visualized on a map. As part of the DH-Lab course at Unibe (Fall 2026), a workflow is to be created and documented.

Source:
- Jakob I Bernoulli (1655-1683) = Reisebüchlein von Jakob I Bernoulli: https://www.e-manuscripta.ch/bau/content/titleinfo/3526103
- Niclaus I Bernoulli (1687-1759) = Reisebüchlein von Niklaus I Bernoulli: https://www.e-manuscripta.ch/content/titleinfo/4296175
- Johann II Bernoulli (1710-1790) = Faksimile are not available yet.
  
Further Source (Textedition):
- https://bebb.dmi.unibas.ch/exist/apps/bebb/related_texts.

Examples of visualizations are already available in the following online editions:
- https://www.johannconradfischer.com/de/
- https://edition-humboldt.de/index.xql?l=de

# [Step 1 Create and/or Analyze Data](Step_1_CreateAnalyzeData/CreateAnalyzeData.md)
It depends on the type of text you have. 

Required questions & steps:
- Is it already in the form of a raw transcript, or not?
- Have the place names already been tagged?
- What are the registers like (do they contain the information needed for such a task)?
- Are the data usable? 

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



