## Project Status

**This project is currently under development.**

The repository contains work in progress, including documentation, scripts, and data processing workflows. The content is subject to change and may not yet be complete.

A public website with further documentation and results is planned.

## Workflow: Visualisation of Locations from Travel Diaries (Using the Bernoulli Family's Travel Diaries as an Example)

### Short Description

This is a subproject of the Basel Edition of the Bernoulli Correspondence (BEBB). In addition to letters, the edition also includes other texts, among them three travel diaries written by different members of the Bernoulli family.

The aim is to visualise the locations mentioned in these travel diaries on a map, distinguishing between places visited and places merely mentioned.

As part of the DH Lab course at the University of Bern (Autumn Semester 2026), a workflow will be developed and documented.

### Sources

- **Jakob I Bernoulli (1655–1705):** [Reisebüchlein von Jakob I Bernoulli](https://www.e-manuscripta.ch/bau/content/titleinfo/3526103)
- **Niclaus I Bernoulli (1687–1759):** [Reisebüchlein von Niklaus I Bernoulli](https://www.e-manuscripta.ch/content/titleinfo/4296175)
- **Johann II Bernoulli (1710–1790):** Facsimiles are not yet available.

**Further source (text edition):**

- [Basel Edition of the Bernoulli Correspondence – Related Texts](https://bebb.dmi.unibas.ch/exist/apps/bebb/related_texts)

### Examples of Existing Visualisations

Examples of geographical visualisations can already be found in the following digital scholarly editions:

- [Johann Conrad Fischer Edition](https://www.johannconradfischer.com/de/)
- [Alexander von Humboldt – Digital Edition](https://edition-humboldt.de/index.xql?l=de)

## [Step 1: Create and/or Analyse Data](Step_1_CreateAnalyzeData/CreateAnalyzeData.md)

The first step depends on the type and state of the available source material.

**Questions and tasks:**

- Is a transcription already available, or does one still need to be created?
- Have the place names already been tagged?
- What information is available in the registers? Do they contain the data required for geographical visualisation?
- Are the existing data suitable for further processing?

## [Step 2: Extract Data](Step_2_ExtractData/extractData.md)

**Questions and tasks:**

- Decide which data should be included in the visualisation.
- Extract the relevant information and prepare it for further processing in a structured format, preferably CSV rather than Excel.

**Required software and tools:**

- Python

## Step 3: Create a Visualisation

**Questions and tasks:**

- Import the extracted data into a visualisation platform such as Nodegoat.
- Configure the data model and geographical visualisation.
- Distinguish between locations visited and locations merely mentioned in the travel diaries.

**Required software and tools:**

- Nodegoat

**Example: Prototype of the travel diary visualisation**

![Travel Diaries – Nodegoat Prototype](images/2026_10_19_ScreenshotNodegoat.png)

## Step 4: Publish the Visualisation

**Questions and tasks:**

- Explore options for embedding or presenting the visualisation on a public website.
- Document the workflow and make the results accessible.

## Licence

The source code in this repository is licensed under the [MIT License](LICENSE).

