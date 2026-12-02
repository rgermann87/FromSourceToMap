# Step 3.3: Configure the Visualisation

Before starting, create the person records and import the combined CSV as described in [Step 3.2](README_Step2_CSVimport.md). Place references must link to their travellers through **Person**. **Ortsbeleg** must contain the optional **Verortung** and **Verlauf** sub-objects.

This example displays points for visited and mentioned places with usable coordinates and lines between suitable consecutive visits. German model names and category values match the extraction and import guides. Adapt the people, colours, and saved setting names to your own project.

## 1. Open Visualisation Settings

Under **Data → Person**, display the travellers to include; in the example, both Bernoulli travellers. Use the data filters to make this selection. The row checkboxes are for multi-object operations and do not determine the visualised selection, as explained in the official [Visualisation documentation](https://nodegoat.net/documentation.s/76/visualisation).

![Displaying the travellers under Data → Person](../../B1_images/Step17_Nodegoat_Visualisation1.png)

Click the **gear icon beside the visualisation icons** to open **Visualisation Settings**.

## 2. Configure the scope

The scope determines which related records and sub-objects are included. Starting from **Person**, select the incoming connection **Person ← Ortsbeleg** through **↑ Person**. This follows the reference from place occurrences back to their traveller in reverse so that the traveller's place references are included. Incoming and outgoing arrows are explained in the official [Scope documentation](https://nodegoat.net/documentation.p/450.m/81/scope).

In the Ortsbeleg branch, enable both sub-objects:

- **[Verortung]** for points representing visited and mentioned places.
- **[Verlauf]** for outgoing travel routes.

Leave **Object Only**, **Collapse**, and the path **Filter** options disabled for this combined view. Remove any earlier **Relation = Erwähnung** filter from the Person/Ortsbeleg path so that visits and their routes are included as well.

![Scope including the incoming Ortsbeleg relation and both sub-objects](../../B1_images/Step18_Nodegoat_Visualisation2.png)

Mentions can have a point only; suitable visits can have both a point and an outgoing line. Click **Apply Settings**. Filters used later inside colour conditions style matching records; they do not need to restrict the overall scope to one category.

## 3. Configure the geographical display

Under **Visual Settings → Geographical**, use these settings:

| Setting | Value | Purpose |
|---|---|---|
| Show Dot | Yes | Display the imported place-reference points. |
| Show Geometry | Yes | Display the imported route geometries. |
| Show Line | No | Suppress automatically generated connection lines. |

The distinction between **Show Geometry** and **Show Line** matters: this map uses the line geometry imported from the CSV. Automatically generated connections could also lead to places that were merely mentioned.

Adjust point sizes and route widths to suit the map. Leave the global **Dot Colour** empty when using the conditions below: a fixed global value overrides other point colours. See the official [Geographical visual settings](https://nodegoat.net/documentation.p/450.m/84/geographical).

![Geographical display settings for points and imported route geometry](../../B1_images/Step19_Nodegoat_Visualisation2.png)

## 4. Set colours using conditions

Under **Data → Ortsbeleg**, open **Conditions** using the banner icon. In the **Nodes** tab, use the **Object** section and select **Object** as the target of each rule. This lets the rule style both the point and any outgoing geometry belonging to that reference.

Use **Highlight Colour** for points and **Geometry Stroke Colour** for route lines. Add a descriptive label for each rule so that the legend explains the colours. The official [Conditions documentation](https://nodegoat.net/documentation.p/450.m/88/conditions) describes these controls and saving condition sets.

![Creating conditions for visit and mention colours](../../B1_images/Step20_Nodegoat_Visualisation3.png)

The screenshot illustrates point highlight colours. Also set **Geometry Stroke Colour** on the visit rules to colour the outgoing routes.

### Example rules

Create two rules per traveller, combining a **Person** reference filter with a **Relation** filter in each rule. Use the exact category values exported by the script.

| Rule label | Person filter | Relation filter | Highlight Colour | Geometry Stroke Colour |
|---|---|---|---|---|
| Jacob – Visits | Jacob I Bernoulli | Aufenthalt | `#ff0000` | `#ff0000` |
| Jacob – Mentions | Jacob I Bernoulli | Erwähnung | `#ff9737` | Leave empty |
| Niclaus – Visits | Niclaus I Bernoulli | Aufenthalt | `#001aff` | `#001aff` |
| Niclaus – Mentions | Niclaus I Bernoulli | Erwähnung | `#00b3ff` | Leave empty |

These colours are examples. Use labels and colours that suit your project, while keeping the differences between travellers and categories clear.

For each rule, click **filter**, select the intended **Person**, and set **Relation** to the relevant category. Both conditions must apply to the record. Do not filter on **Station** for the words Aufenthalt or Erwähnung; that field contains station information.

![Filtering a colour rule by Person and Relation](../../B1_images/Step21_Nodegoat_Visualisation3.png)

Save the condition set with a descriptive name and click **Apply Settings**. Return to **Data → Person** to open the combined map using the intended traveller selection and scope.

## 5. Save the settings and open the map

Save the scope, visual settings, and conditions separately using their **save** controls. For example:

| Settings | Example name |
|---|---|
| Scope | Bernoulli – Journeys and Mentions |
| Visual Settings | Bernoulli – Map Display |
| Conditions for Ortsbeleg | Bernoulli – Visits and Mentions |

Replace these names with names appropriate to your project. Apply the settings in their respective dialogues, then open the geographical visualisation with the **globe icon**.

Check that the date slider includes the journeys you want to display. The two example diaries cover different periods, so a narrow date selection may hide one traveller. Date selection and the legend are described in the official [Visualisation documentation](https://nodegoat.net/documentation.s/76/visualisation).

> [Image placeholder: the final geographical visualisation, showing visit points, mention points, route colours, and the legend.]

## 6. Check the result

Inspect several points and routes against the CSV and diary. Both categories should have points where usable coordinates exist, while routes should connect visits only. Final visits and references with an omitted connection can have a point without an outgoing line. Several references can share coordinates and overlap; the number of visible points is not necessarily the number of imported records.

| Problem | What to check |
|---|---|
| The map has no points or a traveller is missing. | Person links, active data filters, the incoming Ortsbeleg scope, Verortung selection, point coordinates, and the date slider. |
| Points appear but routes are missing. | Verlauf selection, Show Geometry, imported dates and Geometrie, and the CSV's Verlauf_Hinweis values. |
| Lines lead to places that were only mentioned. | Show Line must be No; also check the source visit annotation and the imported route geometry. |
| Points all have the same colour. | The global Dot Colour, the active Ortsbeleg condition set, and each rule's Person and Relation filters. |
| Routes have an unexpected colour. | Geometry Stroke Colour on the matching visit rule; setting Highlight Colour alone only configures the point highlight. |

The route lines directly connect recorded station coordinates. They do not reconstruct historical roads or the exact path taken. Compare the map with the source before drawing conclusions about the journey.

Return to the [Step 3 overview](../README_Visualisation.md) for the relationship between the data model, import, and map.
