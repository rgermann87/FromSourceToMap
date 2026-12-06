# Step 3: Create a Visualisation

This step turns the combined CSV from [Step 2: Extract Data](../A2_Step_2_ExtractData/README_extractData.md) into a geographical visualisation in Nodegoat. The example shows points for visited and mentioned places and direct connections between suitable consecutive visits.

**Required software and access:**

- A [Nodegoat](https://nodegoat.net/) account with access to the intended domain and project.
- Permission to configure the data model, import CSV files, and work with the project's data.
- The checked CSV files produced by the extraction script.

Log in to your Nodegoat environment before starting.

![Logging in to Nodegoat](../B1_images/Step1_Login.png)

## Before starting

Each CSV represents one selected diary XML file, treated by the extraction script as one journey by one traveller. A traveller can have several journeys and CSV files; these should reference the same Person record.

Check that the CSV contains the expected 22 columns, that identifiers are present, and that dates and coordinates have been reviewed. Keep the German column names and category values unless you also adapt the model, import mappings, and colour conditions. In this example, `Aufenthalt` means a visit or stay and `Erwähnung` means a mention.

## Complete the three substeps in order

| Substep | Task | Result |
|---|---|---|
| [3.1: Create the data model](A1_NodegoatSubsteps/README_Step1_Model.md) | Create Person and Ortsbeleg, including the optional Verortung and Verlauf sub-objects. | A model that can store travellers, individual place references, points, and routes. |
| [3.2: Import the CSV](A1_NodegoatSubsteps/README_Step2_CSVimport.md) | Upload the CSV, map its columns, link references to people, and check the imported records. | One Ortsbeleg record per imported CSV data row. |
| [3.3: Configure the visualisation](A1_NodegoatSubsteps/README_Step3_Visualisation.md) | Set the scope, display imported geometry, and define colours by traveller and category. | A map distinguishing visits, mentions, and outgoing travel routes. |

Complete the model and create the Person records before importing the place references. The CSV import links its `Person_ID` values to those existing records.

## How the data are represented

| Element | Contents |
|---|---|
| Person | The traveller, identified by Person_ID. |
| Ortsbeleg | One occurrence of a place in the source, identified by Beleg_ID and assigned to a Reise_ID. |
| Verortung | The reference's date and point coordinates, for both visits and mentions where usable data exist. |
| Verlauf | An optional outgoing line from a visit to the next suitable visit, with a start and end date. |

Repeated references to the same place remain separate records, even if they have the same name, register key, or coordinates. The visit or mention category belongs to the individual occurrence, not to the place in general.

For the point display, use the CSV columns `Datum`, `Latitude`, and `Longitude`. For routes, use `Datum_Start`, `Datum_Ende`, and `Geometrie`. The additional `Punkt_Datum`, `Punkt_Latitude`, and `Punkt_Longitude` columns contain mentions only and remain unmapped in this workflow.

## Adapt the example and interpret the result

Replace the example people, identifiers, template names, saved settings, and colours with values appropriate to your project. The screenshots illustrate the example environment; labels may differ with the interface language or version. Use the field names and mappings in the instructions when adapting the example.

A point represents a recorded place reference. A route line directly connects recorded station coordinates; it does not reconstruct historical roads or prove the exact path taken. Missing or unsuitable data can leave a reference without a visible point or an outgoing line. Several references can also share coordinates and overlap on the map.

After configuring the map, check it against a few passages in the diary and the imported records. Confirm that mentions have no outgoing routes, that the intended travellers and dates are included, and that the legend explains the colours.

**Methodological context:** [Andrews and van Zundert (2018, pp. 28–30)](../README.md#ref-andrews-van-zundert-2018) explain how interfaces contribute to scholarly interpretation. Here, colours distinguish visits from mentions, while lines suggest a sequence of movement. Explain these choices in the legend and accompanying text, including the limits of representative points and direct station-to-station connections. Readers should be able to relate the display back to the recorded evidence.

Start with [Step 3.1: Create the Data Model](A1_NodegoatSubsteps/README_Step1_Model.md).
