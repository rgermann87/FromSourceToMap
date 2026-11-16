# Step 3.3: Configure the Visualisation

Before starting, create the person records and import the combined place-reference CSV as described in [Step 3.2](README_Step2_CSVimport.md). Place references must be linked to their travellers through **Person**. **Ortsbeleg** must contain the optional **Verortung** and **Verlauf** sub-objects.

This example displays points for both visited and mentioned places and lines between suitable consecutive visits. The German model names and category values match the extraction and import guides. Adapt the people, colours, and saved setting names to your own project.

## 1. Open Visualisation Settings

Under **Data → Person**, display the travellers you want to include; in the example, both Bernoulli travellers. Check active filters so that no intended person is excluded.

> [Image placeholder: selecting travellers under Data → Person.]

Click the **gear icon beside the visualisation icons** to open **Visualisation Settings**.

## 2. Configure the scope

Starting from **Person**, select the incoming connection **Person ← Ortsbeleg** through **↑ Person**.

In the same Ortsbeleg branch, enable both sub-objects:

- **[Verortung]** for points representing visited and mentioned places.
- **[Verlauf]** for outgoing travel routes.

Leave **Object Only**, **Collapse**, and **Filter** disabled. Remove any earlier **Relation = Erwähnung** filter from the Person/Ortsbeleg path so that visit records and their routes are included as well.

> [Image placeholder: scope linking Person to Ortsbeleg and enabling both sub-objects.]

The CSV provides point data through **Verortung** and route geometry through **Verlauf**. Mentions have points only; suitable visits may have both a point and an outgoing line. Click **Apply Settings**.

## 3. Configure the geographical display

Under **Visual Settings → Geographical**, use these settings:

| Setting | Value |
|---|---|
| Show Dot | Yes |
| Show Geometry | Yes |
| Show Line | No |

**Show Dot** displays place-reference points. **Show Geometry** displays the imported route geometries. **Show Line = No** suppresses automatically generated connection lines, which could otherwise also lead to places that were only mentioned.

Adjust point sizes and route widths to suit your map.

> [Image placeholder: geographical settings for dots, geometries, and lines.]

## 4. Set colours using conditions

Define person-specific colours through **Conditions**. Leave the global **Dot Colour** empty so that it does not override the individual point colours.

Under **Data → Ortsbeleg → Conditions**, use **Geometry Stroke Colour** for route lines and **Highlight Colour** for points. Choose a colour for each rule. For example, assign a distinct colour to each traveller and use category rules to distinguish visits from mentions where useful.

Then open the rule's filter settings.

> [Image placeholder: creating colour conditions for place references.]

Each rule must filter by the relevant **Person**. For mention points, also use **Relation = Erwähnung**. For visits and their outgoing routes, use **Relation = Aufenthalt**. Since this workflow includes visit points, apply a point highlight colour to the visit rule as well if you want them coloured by person.

> [Image placeholder: condition filters for Person and Relation.]

## 5. Save the settings and open the map

Save the scope and visual settings separately with **save**, using descriptive names. For example:

- **Scope:** Bernoulli – Journeys and Mentions
- **Visual Settings:** Bernoulli – Map Display

Replace these example names with names appropriate to your project.

Click **Apply Settings**, then open the geographical visualisation with the **globe icon**.

> [Image placeholder: opening the geographical visualisation.]

Check that both visited and mentioned places appear as points, that routes connect only visits, and that colours identify the intended travellers. The route lines directly connect recorded stations; they do not show reconstructed historical roads.
