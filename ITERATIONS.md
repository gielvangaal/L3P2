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

### Bevindingen
| ID | Datum | Bevinding |
|---|---|---|
| I1-BEV1 | 29/11/2026 | Meerdere EDA-functies lopen stuk op kolommen met datatype object. |
| I1-BEV2 | 29/11/2026 | Categorische waarden zijn gecodeerd en daardoor lastig te interpreteren. |
| I1-BEV3 | 29/11/2026 | Sommige attributen bevatten meerdere categorische waarden per record. |
| I1-BEV4 | 01/12/2026 | Technische besluiten worden momenteel kort vastgelegd. De vraag is of het gebruik van ADR's en SDR's meerwaarde biedt voor de onderbouwing en traceerbaarheid van deze besluiten. |
| I1-BEV5 | 01/12/2026 | Een datatypeconversie is nodig om de EDA correct uit te kunnen voeren. Hiervoor wordt een herbruikbare functie opgesteld die zowel tijdens Data Understanding (fase 2) als Data Preparation (fase 3) wordt toegepast. |
| I1-BEV6 | 01/12/2026 | Het uitstellen van alle verbeteringen tot het einde van een iteratie blijkt niet haalbaar, omdat sommige bevindingen de voortgang van het project blokkeren. |

### Evaluatie
- 29/11: De huidige datatypes verhinderen een betrouwbare numerieke analyse.
- 29/11: Gecodeerde categorische waarden bemoeilijken de interpretatie van de dataset en de resultaten van de EDA.
- 29/11: Attributen met meerdere categorische waarden vereisen een passende encodingtechniek.
- 01/12: Het gebruik van ADR's en SDR's biedt mogelijk meerwaarde voor de onderbouwing van technische besluiten, maar brengt ook extra administratieve werkzaamheden met zich mee.
- 01/12: Door de datatypeconversie onder te brengen in een centrale functie kan dezelfde logica worden toegepast tijdens fase 2 en 3. Hiermee wordt dubbele code voorkomen en de consistentie gewaarborgd.
- 01/12: Datatypeconversie, label mapping en data encoding worden aangemerkt als blokkerend. Deze moeten tussentijds worden opgepakt om de huidige iteratie te kunnen vervolgen.

### Besluiten
| ID | Datum | ID bevinding | Besluit |
|---|---|---|---|
| I1-BES1 | 29/11/2026 | - | Er wordt een centraal iteratielogboek bijgehouden om het ontwikkelproces vast te leggen. |
| I1-BES2 | 29/11/2026 | - | Bevindingen worden eerst verzameld en vervolgens geëvalueerd voordat besluiten worden genomen. |
| I1-BES3 | 29/11/2026 | I1-BEV1 | Datatypes worden waar nodig gecorrigeerd middels een centrale functie. |
| I1-BES4 | 29/11/2026 | I1-BEV2 | Er wordt een centrale functie voor label mapping ontwikkeld om categorische waarden leesbaar te maken. |
| I1-BES5 | 29/11/2026 | I1-BEV3 | Data encoding wordt toegepast om attributen met meerdere categorische waarden geschikt te maken voor machine learning. |
| I1-BES6 | 01/12/2026 | I1-BEV4 | Er wordt geëxperimenteerd met ADR's en SDR's om relevante architectuur- en softwaretechnische keuzes uitgebreider te onderbouwen. De meerwaarde hiervan wordt gedurende het iteratieve ontwikkelproces geëvalueerd. |
| I1-BES7 | 01/12/2026 | I1-BEV5 | De centrale datatypeconversiefunctie uit I1-BES3 wordt zowel tijdens Data Understanding (fase 2) als Data Preparation (fase 3) toegepast. |
| I1-BES8 | 01/12/2026 | I1-BEV6 | Blokkerende bevindingen worden tussentijds opgelost om de voortgang van het project te waarborgen. Overige bevindingen worden aan het einde van de iteratie geëvalueerd en indien nodig meegenomen naar de volgende iteratie. |

### Tussentijdse actiepunten
- [ ] Gewenste datatypes per attribuut inventariseren.
- [ ] Centrale datatypeconversiefunctie ontwikkelen en testen.
- [ ] Datatypeconversie integreren in fase 2 en 3.
- [ ] Centrale label mapping-functie ontwikkelen en toepassen.
- [ ] Geschikte data encoding selecteren en toepassen.
- [ ] EDA opnieuw uitvoeren na datatypeconversie en label mapping.

### Actiepunten aan einde van iteratie
- [ ] Templates voor ADR's en SDR's opstellen.
- [ ] Referentiekolom toevoegen aan de besluitentabel.
- [ ] Relevante besluiten uitwerken in ADR's of SDR's.
- [ ] Meerwaarde en administratieve belasting evalueren.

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