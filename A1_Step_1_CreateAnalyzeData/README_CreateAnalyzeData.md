# Step 1: Create and/or Analyse Data
## Data

### Sources
In our example, we already have a transcription, or rather a prototype of the edition. In two of the documents:
- Places are already tagged.
- References have already been created in a register. (If necessary, I will add an extra step to explain this process, as the GeoNames API was used for this task.)


### Places
In the next substep, we will examine which data can be used for which kind of visualisation:
- Not every place could be identified or geographically located 
> Some examples will be provided - Give the numbers of each document, obwohl viele durch Recherche verortned werden konnten.
- We have the following categories: "Gemeinde", "Gebirge", "Kontinent-Kulturraum", "Quelle", "Gewässer", "Strasse-Übergang", "Verwaltungseinheit", and "Weiteres".
> Ortserwähnungen noch ins englische Übersetzen.
> Fixe aufteilung von Anfang. Wie was genommen wurde
> Schwächen erwähnen, Q-Werte fehlen.
  - Every category can be used in this or the other way. Point or travel. Mainly, data relating to municipalities and some of the geographical locations can be used for this task.
  - Sources, bodies of water, mountains, etc., show a different kind to our specific visualisation. which will corrupt our task.
> Flächen oder Lauf sind keine Linien, besitzen zwar Koordinaten, aber erscheinen unexakt.
- There is a difference between places which are visited or just mentioned:
> Some examples will be provided - Rigi Beispiel oder woher der Pass gestempelt werden musste.

For this reasons a distinction must be made between places that were actually visited and places that were merely mentioned in the document.
- Solution was to get an additional attribut for visited places

  
**Required software and tools:**

- Oxygen or other XML Editor
- Transkribus (if necessary)
- Python and LLM for NER (if necessary)
- GeoNames API and Google Maps (used for identifying and referencing geographical locations)
