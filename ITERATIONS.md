# Iteratielogboek

## ITER-001

- Startdatum: 29/11/2026
- Status: In progress

### Doel

Een volledige ML-cyclus doorlopen en een baseline vaststellen op basis van evaluatiemetrieken. Tevens kennismaken met het onderzoeksproces en de iteratieve werkwijze.

### Onderdelen

| Fase | Status |
|---|---|
| 1. Business Understanding | Completed |
| 2. Data Understanding | In progress |
| 3. Data Preparation | Pending |
| 4. Modeling | Pending |
| 5. Evaluation | Pending |
| 6. Deployment | Pending |

### Bevindingen, evaluaties en besluiten

| ID | Datum | Bevinding | Evaluatie | Besluit |
|---|---|---|---|---|
| I1-001 | 29/11/2026 | Behoefte aan centrale verslaglegging van het iteratieve ontwikkelproces. | Bevindingen en besluiten moeten herleidbaar zijn. | Centraal iteratielogboek bijhouden. Bevindingen evalueren voordat besluiten worden genomen. |
| I1-002 | 29/11/2026 | EDA-functies lopen stuk op kolommen met datatype `object`. | De huidige datatypes verhinderen een betrouwbare numerieke analyse. | Centrale datatypeconversiefunctie ontwikkelen. |
| I1-003 | 29/11/2026 | Categorische waarden zijn gecodeerd. | De codering bemoeilijkt de interpretatie van de data en EDA-resultaten. | Centrale label mapping-functie ontwikkelen. |
| I1-004 | 29/11/2026 | Attributen bevatten meerdere categorische waarden per record. | Aanvullende encoding is noodzakelijk. | Data encoding toepassen. |
| I1-005 | 01/12/2026 | Technische besluiten worden beperkt onderbouwd. | ADR's en SDR's bieden mogelijk meerwaarde, maar verhogen de administratieve belasting. | Experimenteren met ADR's en SDR's. |
| I1-006 | 01/12/2026 | Datatypeconversie is zowel in fase 2 als fase 3 nodig. | Een centrale functie voorkomt dubbele code en waarborgt consistentie. | Dezelfde conversiefunctie in beide fasen toepassen. |
| I1-007 | 01/12/2026 | Het uitstellen van verbeteringen tot het einde van de iteratie blokkeert de voortgang. | Datatypeconversie, label mapping en encoding zijn noodzakelijk om verder te kunnen. | Blokkerende bevindingen tussentijds oppakken. Overige bevindingen aan het einde van de iteratie evalueren. |
| I1-008 | 04/12/2026 | Datatypeconversie alleen is onvoldoende voor attributen met meerdere categorische waarden. | Multi-hot encoding maakt de afzonderlijke waarden analyseerbaar. | Multi-hot encoding toepassen. |
| I1-009 | 04/12/2026 | Numerieke attributen bevatten bandbreedtes. | Opsplitsing behoudt de beschikbare informatie over beide grenswaarden. | Bandbreedtes opsplitsen in minimum- en maximumkolommen. |
| I1-010 | 04/12/2026 | CSV behoudt de vastgestelde datatypes niet. | Parquet ondersteunt het behoud van datatypes. | Verwerkte dataset opslaan als Parquet. Oorspronkelijke CSV behouden. |
| I1-011 | 04/12/2026 | Het aantal kolommen neemt toe van 23 naar 123 bij 173 records. | De verhouding tussen potentiële features en records vormt mogelijk een risico op overfitting. | Nog te bepalen. |
| I1-012 | 04/12/2026 | Binaire categorische variabelen worden door de EDA-functies als numeriek behandeld. | Technische en statistische datatypes moeten worden onderscheiden. | EDA-functies aanpassen op basis van statistische datatypes. |
| I1-013 | 04/12/2026 | De datavoorbereiding binnen fase 2 heeft de vorm aangenomen van een kleinschalig ETL-proces. | De noodzaak om werkzaamheden uit fase 3 naar voren te halen bevestigt de iteratieve aard van CRISP-DM. | Initiële preprocessing opnemen in fase 2. Definitieve ML-datavoorbereiding blijft onderdeel van fase 3. |
| I1-014 | 04/12/2026 | Het gebruik van notebooks biedt meer overzicht tijdens het onderzoek. | Nog te evalueren. | Nog te bepalen. |
| I1-015 6-12-2026 huidige lokboek is te verbose, meer overzicht nodig, herschreven naar iets overzichtleijkers


### Tussentijdse actiepunten

- [x] Gewenste datatypes per attribuut inventariseren. (I1-002)
- [x] Centrale datatypeconversiefunctie ontwikkelen en testen. (I1-002)
- [x] Datatypeconversie integreren in fase 2. (I1-006)
- [ ] Datatypeconversie integreren in fase 3. (I1-006)
- [x] Centrale label mapping-functie ontwikkelen en toepassen. (I1-003)
- [x] Geschikte data encoding selecteren en toepassen. (I1-004, I1-008)
- [x] Numerieke bandbreedtes opsplitsen. (I1-009)
- [x] Verwerkte dataset exporteren en importeren middels Parquet. (I1-010)
- [x] Initieel ETL-proces realiseren ten behoeve van EDA. (I1-013)
- [ ] Ontwerpdocument actualiseren op basis van bevindingen en besluiten.
- [ ] EDA-functies aanpassen aan de nieuwe datastructuur. (I1-012)
- [ ] EDA opnieuw uitvoeren na initiële preprocessing.
- [ ] Bevindingen uit de EDA evalueren en vastleggen.

### Actiepunten aan einde van iteratie

- [ ] Templates voor ADR's en SDR's opstellen. (I1-005)
- [ ] Referentiekolom toevoegen aan het logboek.
- [ ] Relevante besluiten uitwerken in ADR's of SDR's. (I1-005)
- [ ] Meerwaarde en administratieve belasting evalueren. (I1-005)

### EDA-evaluatie

#### 2.2.3 Cardinality – I1-EDA1

Datum: 04/12/2026

| Bevinding | Evaluatie | Besluit |
|---|---|---|
| `name` bevat 173 unieke waarden. | Functioneert feitelijk als identifier. | Verwijderen tijdens fase 3. |
| `family` bevat 23 unieke waarden. | De familie waartoe een paddenstoel behoort, kan relevante informatie bevatten voor classificatie. | Behouden en encoden tijdens fase 3. |
| `veil-type_universal` bevat één unieke waarde. | Geen variatie in de aanwezige waarden. | Verwijderen tijdens fase 3. |
| Overige encoded attributen bevatten twee unieke waarden. | Komt overeen met de verwachte binaire representatie. | Geen actie. |
| Numerieke attributen bevatten tussen de 12 en 21 unieke waarden. | Voldoende variatie aanwezig. | Behouden. |

#### 2.2.4 Descriptive Statistics – I1-EDA2

Datum: 06/12/2026

| Bevinding | Evaluatie | Besluit |
|---|---|---|
| Alle numerieke attributen bevatten 173 waarden. | Geen ontbrekende waarden. | Geen actie. |
| Gemiddelden liggen boven de medianen. | Mogelijk rechtsscheve verdelingen. | Voor de baseline geen transformatie toepassen. |
| Relatief hoge maximumwaarden aanwezig. | Mogelijke outliers, maar niet aantoonbaar onjuist. | Behouden. |
| Nulwaarden aanwezig bij steelafmetingen. | Kunnen duiden op het ontbreken van een steel. | Voorlopig behouden. |

#### 2.2.5 Variance – I1-EDA3

Datum: 06/12/2026

| Bevinding | Evaluatie | Besluit |
|---|---|---|
| `veil-type_universal` heeft een variantie van 0 en bevat 94,8% ontbrekende waarden. | Nauwelijks bruikbare informatie. | Verwijderen tijdens fase 3. |
| `habitat_waste`, `stem-color_buff`, `habitat_urban` en `ring-type_movable` komen slechts één keer voor. | Zeldzame kenmerken, maar mogelijk relevant voor classificatie. | Behouden voor de baseline. |
| Numerieke attributen verschillen sterk in variantie en schaal. | Schaalverschillen kunnen bepaalde algoritmen beïnvloeden. | Feature scaling toepassen bij schaalgevoelige algoritmen. |

#### 2.3.1 Class Distribution – I1-EDA4

Datum: 06/12/2026

| Bevinding | Evaluatie | Besluit |
|---|---|---|
| De trainingsdata bevat 77 niet-eetbare of niet-aanbevolen en 61 eetbare paddenstoelen. | Geen sterke class imbalance. | Geen class balancing toepassen. |

#### 2.3.2.1 Histograms – I1-EDA5

Datum: 06/12/2026

| Bevinding | Evaluatie | Besluit |
|---|---|---|
| Numerieke attributen vertonen rechtsscheve verdelingen. | Kleine afmetingen komen vaker voor dan grote afmetingen. | Geen aanvullende transformaties toepassen. |
| Enkele opvallend hoge waarden zijn zichtbaar. | Mogelijke outliers, maar niet aantoonbaar onjuist. | Behouden voor de baseline. |

#### 2.3.2.2 Pearson Correlation Matrix – I1-EDA6

Datum: 06/12/2026

| Bevinding | Evaluatie | Besluit |
|---|---|---|
| Minimum- en maximumafmetingen vertonen sterke correlaties (0,83–0,90). | Attributen bevatten mogelijk overlappende informatie. | Behouden voor de baseline. |
| Maximale hoeddiameter en maximale steeldikte hebben een correlatie van 0,83. | Paddenstoelen met een grotere hoed hebben doorgaans een dikkere steel. | Geen actie. |

### Actiepunten Data Preparation

- [ ] Attribuut `name` verwijderen.
- [ ] Attribuut `veil-type_universal` verwijderen.
- [ ] Attribuut `family` encoden.
- [ ] Feature scaling implementeren voor schaalgevoelige algoritmen.

### Model-evaluatie

### Eindevaluatie

### Verbeterpunten volgende iteratie