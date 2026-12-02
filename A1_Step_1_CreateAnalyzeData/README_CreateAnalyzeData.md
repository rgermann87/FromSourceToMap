# Step 1: Create and/or Analyse Data
## Data

**Required software and tools:**

- Oxygen or other XML Editor
- If necessary (Transkribus, Python and LLM for NER (if necessary)

### Sources
In our example, we already have a transcription, or rather a prototype of the edition. In two of the documents. [Description of the documents in Frontpage](README.md).

The places in the files must be tagged and be referenced correctly. If a place in the files doesn't exist as register, so must be created a [new place register entry](A1_Step_1_CreateAnalyzeData/A1a_CreatingRegister/README_CreatePlaceRegister.md).


### Places
In the next substep, we will examine which data can be used for which kind of visualisation:

##### Not every place could be identified or geographically located 

| Dokument | Places | Identification |
|---|---|---|
| Jacob I Bernoulli Reisen 1676-1683  | 3006 | 2848 |
| Niclaus I Bernoulli Reisen 1705-1719 | 780 | 771 |

Examples:

Jacob I Bernoulli, Reisebüchlein at 14 march 1680:
![Bsp. Fauxbourg](/B1_images/A2_ExampleFauxbourg.png)  
"*...von Orleans verreißt durch die fauxbourg, so fast 1 stund lang*"



Nicolaus I Bernoulli, Reisebüchlein at 28 august 1705:
![Bsp. Gaststätte](/B1_images/A1_ExampleWappenJerusalem.png)  
"*...logiret in t'Wapen van Jerusalem*" 




#### Not every type, which was located is useful for a visualisation

One of the reasons was how and what was recorded in the registry. Several factors played a role here. The categories were subdivided based on similar criteria or in accordance with the hallernet.org (now: https://republique-des-lettres.ch/) project.

We have the following categories: 

| Categorie | Meaning (Translation) | Data |
|---|---|---|
| Gemeinde | municipalities, villages, cities (populated places) | API from geonames |
| Gebirge | mountains, mountain peaks, mountain ranges | googlemaps, Wikipedia, etc. (manuel)  |
| Kontinent-Kulturraum | continents, cultural places (Europe, Italy, Germany) | googlemaps, Wikipedia, etc. (manuel) |
| Verwaltungseinheit | administrative Unit, countries and counties with a specific territorial border | googlemaps, Wikipedia, etc. (manuel) |
| Quelle | sources, fountains, baths | googlemaps, Wikipedia, etc. (manuel) |
| Gewässer | waters, lakes, rivers | googlemaps, Wikipedia, etc. (manuel) |
| Strasse-Übergang | streets, roads, passports, bridges, alleys | googlemaps, Wikipedia, etc. (manuel) |
| Weiteres | further | googlemaps, Wikipedia, etc. (manuel) |

For the coordinates of the municipalities, the Geonames API was used. The remaining information was also automatically extracted from the dataset here, but with the option to adjust it later in the XML file. For the other categories, the data was extracted semi-automatically from Wikipedia or Google Maps and adjusted accordingly. There are rules governing how the coordinates of a river’s source are determined. For areas such as lakes, continents, or countries, the center should be used whenever possible. Although it is also possible to reference entire areas, this method was chosen because river courses and country borders change over time, and incorporating them would require more resources than seems feasible.

One current shortcoming is that we did not include any Wikidata information in the entry. This could be added in the future in the appropriate fields.

It quickly becomes clear that not every category seems suitable for our task—or rather, that some filtering is necessary. While areas (“continental cultural region,” “administrative unit,” etc.) or the source coordinates of rivers would distort our visualization, the coordinates of the municipalities seem perfect for our task. Unfortunately, it was not possible to automate this task.

Even if the coordinates seem suitable for a category such as “Municipality,” there is a difference between whether the locality was actually visited or merely mentioned in the document.

Jacob I Bernoulli, Reisebüchlein at 24 September 1683:
![Bsp. Rigi](/B1_images/A3_ExampleRigi.png)  
"*Wir haben einen man gedingt, der uns folgenden tags solte auf den Riginberg führen, haben es aber wegen eingefallenen Nebels underwegen gelassen.*"


Nicolaus I Bernoulli, Reisebüchlein at 7 June 1712:
![Bsp. Rigi](/B1_images/A4_ExamplePass.png)  
"*Den 7.ten Dachsland, hier haben wir uns über 8 stund auffgehalten, weil mann die päss nach Etlingen zu dem Keyserlichen General schicken müssen, Schreck, Germersheim, übernacht.*"



For this reasons a distinction must be made between places that were actually visited and places that were merely mentioned in the document.
- Solution was to get an additional attribut for visited places
- Numbers of n

  

