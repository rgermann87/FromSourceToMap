# Step 1: Create and/or Analyse Data
## Data

In our example, we already have a transcription, or rather a prototype of the edition. In two of the documents:
- Most places are already tagged.
- References have already been created in a register. (If necessary, I will add an extra step to explain this process, as the GeoNames API was used for this task.)

In the next substep, we will examine which data can be used for visualisation:
- Not every place could be identified or geographically located (some examples will be provided).
- We have several categories: "Gemeinde", "Gebirge", "Kontinent-Kulturraum", "Quelle", "Gewässer", "Strasse-Übergang", "Verwaltungseinheit", and "Weiteres".
  - Not every category is relevant to our task. Mainly, data relating to municipalities and other geographical locations are useful.
  - Sources, bodies of water, mountains, etc., are not relevant to our specific visualisation.
  - A distinction must be made between places that were actually visited and places that were merely mentioned in the document.
 
**Required software and tools:**

- Oxygen XML Editor
- Transkribus (if necessary)
- Python (if necessary)
- GeoNames API (used for identifying and referencing geographical locations)
