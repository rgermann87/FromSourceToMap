# Step 3.1: Create the Data Model in Nodegoat

This step requires access to [Nodegoat](https://nodegoat.net/) and permission to edit the model and project settings. Keep a checked CSV from [Step 2: Extract Data](../../A2_Step_2_ExtractData/README_extractData.md) available so that you can compare its headings with the fields below.

The example model distinguishes travellers, individual place references, and connections between visited stations. Under **Model → Model → Object Types**, create two object types:

![Opening the Object Types section](../../B1_images/Step2_Nodegoat_Modell_Selecting.png)

| Object type | Purpose |
|---|---|
| Person | Travellers; Jacob I and Niclaus I Bernoulli in this example |
| Ortsbeleg | An individual place occurrence with point data and an optional connection to the next station |

Each selected diary XML file produces one combined CSV, treated as one journey by a single traveller, containing visits, mentions, and outgoing routes. Multiple journeys by the same traveller should reference the same Person record. **Ortsbeleg** has two optional sub-objects: **Verortung** for points and **Verlauf** for lines. Verortung displays both visited and mentioned places with usable coordinates. Suitable consecutive visits are connected by a Verlauf.

## Using this model for your own project

The people, identifiers, and names below belong to the example project. Replace them with your own data. German model and CSV field names are retained to match the extraction script and the following import guide: **Ortsbeleg** means place reference, **Verortung** means location, and **Verlauf** means route. You can choose other names, provided the model, CSV mappings, and visualisation settings remain consistent.

The register describes a place, while Ortsbeleg describes an occurrence of that place in the diary. Repeated occurrences remain separate records even when their place name, Key, and coordinates are identical. Use Beleg_ID to distinguish them.

## 1. Create the Person object type

Under **Model → Model → Object Types**, create an object type named **Person**.

![Configuring the Person object type](../../B1_images/Step7_Nodegoat_Modell_Person.png)

Add the following field in the **Object** section:

| Field | Data type | Settings |
|---|---|---|
| Person_ID | String | Enable Required and Unique |

`Person_ID` links imported place references to the correct person. It must match the value in the CSV's `Person_ID` column.

Keep **Fixed Field** enabled for the person's name. Click **Save Object Type**.

### Activate the object type in the project

1. Go to **Management → Projects**.
2. Open the intended project with **edit**. If none exists, use **Add Project**.

![Opening the project settings](../../B1_images/Step3_Nodegoat_Modell_PersonAktivieren1.png)

3. Open the **Model** tab in the project settings.
4. Enable **Person**.
5. Click **Save Project**.

![Enabling Person in the project model](../../B1_images/Step4_Nodegoat_Modell_PersonAktivieren2.png)

### Create the person records

The **Person** type is now available for data entry. Under **Data → Person**, create the travellers.

![Adding Person records](../../B1_images/Step5_PersonenAnlegen.png)

The example uses these records:

| Name | Person_ID |
|---|---|
| Jacob I Bernoulli | pers_DE-588-118509950 |
| Niclaus I Bernoulli | pers_DE-588-119166895 |

The Python script reads `Person_ID` from the `key` attribute at `teiHeader/fileDesc/titleStmt/author/persName`. Check existing person records against this identifier before creating new ones. For your own project, use the identifiers from your XML and CSV files.

Enter the name in the existing name field and the identifier in the additional **Person_ID** field.

![Entering a person name and Person_ID](../../B1_images/Step6_PersonenAnlegen2.png)

## 2. Create the Ortsbeleg object type

Under **Model → Model → Object Types**, create an object type named **Ortsbeleg**. Each record represents one occurrence of a place in the diary.

![Creating the Ortsbeleg object type](../../B1_images/Step8_Nodegoat_Modell_Place1.png)

### Fields in the Object section

Use the field names in the table below. For **Person**, choose **Reference: Object Type** (or **Referenz: Object Type**) and set the target to **Person**.

| Field | Data type | Purpose |
|---|---|---|
| Person | Reference: Object Type → Person | Link to the traveller |
| Ortschaft | String | Place name from the diary |
| Key | String | Identifier of the place-register entry |
| Relation | String | Aufenthalt (visit) or Erwähnung (mention) |
| Station | String | Station information from the XML attribute `n` |
| Beleg_ID | String | Unique identifier of the individual place occurrence |
| Reise_ID | String | Shared journey identifier |
| Verlauf_Name | String | Departure and destination of an outgoing connection |
| Abschnitt_ID | String | Identifier of the outgoing connection |
| Reihenfolge | Number (integer) | Position of the station pair within the journey |
| von_Beleg | String | Beleg_ID of the departure reference |
| nach_Beleg | String | Beleg_ID of the destination reference |
| Verlauf_Hinweis | String | Note about a skipped connection or the final visit |

Enable **Required** for **Person**, **Beleg_ID**, and **Reise_ID**. Also enable **Unique** for **Beleg_ID**. Leave **Station** and all route fields optional. Mentions have no station information or outgoing route. The last visit and unsuitable connections also have no outgoing route geometry; `Verlauf_Hinweis` explains why.

Leave **Multiple** disabled for the fields in this example, including **Person**, so that each reference links to one traveller. Do not make **Ortschaft**, **Key**, **Person**, or **Reise_ID** Unique: many place occurrences can share those values. Person_ID is unique within the Person type; Beleg_ID is unique within Ortsbeleg.

Enable **Overview** for fields you want to see in the overview, such as Person, Ortschaft, Key, Relation, Station, Beleg_ID, and Reise_ID.

### Generate object names from Ortschaft

1. Enable **Name** for **Ortschaft**.
2. Disable **Fixed Field** in the **Object Name** section.
3. Enable **In Overviews** to display the place name in the overview.

![Selecting Ortschaft for the object name](../../B1_images/Step9_Nodegoat_Modell_Place2.png)

![Object name and overview settings](../../B1_images/Step10_Nodegoat_Modell_Place3.png)

Do not enable **Name** for the other Object fields. A reference to Basel will then be displayed with the name Basel.

### Meaning of the identifiers and categories

| Field | Meaning |
|---|---|
| Key | Identifies the place. Repeated occurrences of the same place can share a Key. |
| Beleg_ID | Identifies one place occurrence in the XML. |
| Reise_ID | XML filename without its extension; shared by all references from that file. |
| Abschnitt_ID | For a suitable outgoing connection, combines the departure and destination Beleg_ID values. |
| Relation | Contains the category Aufenthalt or Erwähnung. |
| Station | Contains the station number or other content of the XML attribute `n`. |

**Aufenthalt** and **Erwähnung** belong in **Relation**. Use filters such as **Relation = Aufenthalt** for categories and colour rules. **Station** holds station information.

`von_Beleg` and `nach_Beleg` are text fields. The line geometry already contains the connection's coordinates. **Person** is the only object reference in this combined structure.

The CSV's date, coordinate, and geometry columns will map to built-in sub-object fields. Do not create additional Object fields named Datum, Latitude, Longitude, Datum_Start, Datum_Ende, or Geometrie for the mappings below.

## 3. Create the Verortung sub-object

In **Ortsbeleg**, go to **Sub-Object** and use **add** to create a sub-object named **Verortung**.

![Date settings for Verortung and Verlauf](../../B1_images/Step11_Nodegoat_Modell_Subobject1.png)

![Point and geometry location settings for the sub-objects](../../B1_images/Step12_Nodegoat_Modell_Subobject2.png)

| Setting | Value |
|---|---|
| Single | Enabled |
| Required | Disabled |
| Date | Single |
| Date Default | Point |
| Location | Yes |
| Location Default | Point |

**Single** permits at most one Verortung per Ortsbeleg, not one per traveller or unique place. **Required** remains disabled so that records without usable point data can still be stored. These options are described in the official [Object Type documentation](https://nodegoat.net/documentation.p/450.m/52/object-type).

Verortung stores dates and coordinates for visited and mentioned places. Use these import mappings:

| CSV column | Target field |
|---|---|
| Datum | [Verortung] Date Start |
| Latitude | [Verortung] Location Latitude |
| Longitude | [Verortung] Location Longitude |

The CSV also contains `Punkt_Datum`, `Punkt_Latitude`, and `Punkt_Longitude`, populated only for mentions. Use the original three columns above to display both visited and mentioned places.

## 4. Create the Verlauf sub-object

In the same **Ortsbeleg** type, use **Sub-Object → add** to create a second sub-object named **Verlauf**.

| Setting | Value |
|---|---|
| Single | Enabled |
| Required | Disabled |
| Date | Period |
| Date Default | Point |
| Location | Yes |
| Location Default | Geometry |

Single allows one outgoing route per Ortsbeleg. Leave Required disabled because mentions, final visits, and unsuitable connections have no outgoing line. The Date and Location settings are separate: Verlauf uses a date period and a geometry location.

Use these import mappings:

| CSV column | Target field |
|---|---|
| Datum_Start | [Verlauf] Date Start |
| Datum_Ende | [Verlauf] Date End |
| Geometrie | [Verlauf] Location Geometry |

An outgoing line belongs to its departure reference, which can also have a point under Verortung. The Python script connects suitable consecutive exported visits by the same traveller on the same journey, in XML order. It does not sort by Station or date; this preserves the source order of multiple visits on the same day.

Missing or invalid coordinates, identical points, imprecise dates, and dates in reverse order are explained in **Verlauf_Hinweis**. Lines represent direct connections between recorded stations; they do not reconstruct the actual roads travelled.

Click **Save Object Type**.

## 5. Activate Ortsbeleg in the project

1. Under **Management → Projects**, open the intended project with **edit**.
2. Enable **Person** and **Ortsbeleg** in the **Model** tab.
3. Click **Save Project**.
4. Under **Data → Ortsbeleg → Add Ortsbeleg**, check that all Object fields and the optional **Verortung** and **Verlauf** sub-objects are available. Close this inspection form with **Cancel**.

In the combined CSV workflow, points and lines both belong to **Ortsbeleg**. If an older setup uses a separate **Reiseabschnitt** (journey segment) type, you can deactivate it in the project after checking the combined display. Deleting an object type also deletes its stored data.

## 6. Check the model before importing

- Person_ID values match the CSV files.
- Person references the Person object type.
- Beleg_ID is Required and Unique.
- Ortschaft, Key, Person, and Reise_ID allow repeated values across different records.
- Ortschaft generates the object name.
- Station and the route fields are optional.
- Verortung and Verlauf are Single and optional.
- Verortung uses a point location; Verlauf uses geometry.
- Date and location columns have built-in sub-object import targets.
- Person and Ortsbeleg are enabled in the intended project.

Continue with the [CSV import guide](README_Step2_CSVimport.md). Its import targets use the fields and sub-objects created here.
