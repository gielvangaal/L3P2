# Iteratielogboek

## ITER-001

- Startdatum: 29/11/2026
- Status: In progress

### Doel
Een volledige ML-cyclus doorlopen en een baseline vaststellen op basis van evaluatiemetrieken. Tevens kennismaken met het onderzoeksproces en de iteratieve werkwijze.

### Onderdelen

### Bevindingen
| ID | Datum | Bevinding |
|---|---|---|
| I1-BEV1 | 29/11/2026 | Meerdere EDA-functies lopen stuk op kolommen met datatype object. |
| I1-BEV2 | 29/11/2026 | Categorische waarden zijn gecodeerd en daardoor lastig te interpreteren. |
| I1-BEV3 | 29/11/2026 | Sommige attributen bevatten meerdere categorische waarden per record. |

### Evaluatie
- 29/11: De huidige datatypes verhinderen een
  betrouwbare numerieke analyse.

### Besluiten
| ID | Datum | ID bevinding | Besluit |
|---|---|---|---|
| I1-BES1 | 29/11/2026 | - | Er wordt een centraal iteratielogboek bijgehouden om het ontwikkelproces vast te leggen. |
| I1-BES2 | 29/11/2026 | - | Bevindingen worden eerst verzameld en vervolgens gezamenlijk geëvalueerd voordat besluiten worden genomen. |
| I1-BES3 | 29/11/2026 | I1-BEV1 | Datatypes worden waar nodig gecorrigeerd middels een centrale functie. |
| I1-BES4 | 29/11/2026 | I1-BEV2 | Er wordt een centrale functie voor label mapping ontwikkeld om categorische waarden leesbaar te maken. |
| I1-BES5 | 29/11/2026 | I1-BEV3 | Data encoding wordt toegepast om attributen met meerdere categorische waarden geschikt te maken voor machine learning. |
### Actiepunten
- [ ] Datatypes inventariseren en corrigeren.
- [ ] Label mapping i.v.m. 

### EDA-evaluatie
| Analyse | Bevinding | Conclusie | Besluit |
|---|---|---|---|
| Cardinality | — | — | — |
| Class distribution | — | — | — |
| Descriptive statistics | — | — | — |
| Histograms | Geen numerieke kolommen herkend | Analyse momenteel niet mogelijk | Datatypes onderzoeken |
| Pearson correlation | Lege correlatiematrix vermoed | Analyse momenteel niet bruikbaar | Datatypes onderzoeken |
| Boxplots | — | — | — |
| Frequency distribution | Gecodeerde en multivalued waarden | Beperkte interpreteerbaarheid | Label mapping en representatie onderzoeken |
| Crosstabs | Meerdere waarden worden als één categorie behandeld | Mogelijk vertekend beeld | Multivalued attributen onderzoeken |
| Cramér's V | — | — | — |
| Information gain | — | — | — |
| Missing values | — | — | — |
| Duplicates | — | — | — |
| Invalid values | — | — | — |

### Model-evaluatie
### Eindevaluatie
### Verbeterpunten volgende iteratie