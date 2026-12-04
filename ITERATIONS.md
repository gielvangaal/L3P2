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
| I1-BEV7 | 04/12/2026 | Alleen datatypeconversie is onvoldoende om de dataset geschikt te maken voor EDA, omdat attributen meerdere waarden per record bevatten. |
| I1-BEV8 | 04/12/2026 | Numerieke attributen bevatten bandbreedtes in plaats van individuele meetwaarden. |
| I1-BEV9 | 04/12/2026 | Bij het exporteren naar CSV blijven de vastgestelde datatypes niet behouden. |
| I1-BEV10 | 04/12/2026 | Door encoding neemt het aantal kolommen toe van 23 naar 123, terwijl het aantal records gelijk blijft op 173. |
| I1-BEV11 | 04/12/2026 | De EDA-functies maken onvoldoende onderscheid tussen technische en statistische datatypes. Binaire categorische variabelen worden hierdoor ook als numerieke variabelen geanalyseerd. |
| I1-BEV12 | 04/12/2026 | Als vervolg op I1-BEV5 en I1-BEV6 blijkt dat de benodigde datavoorbereiding binnen fase 2 inmiddels de vorm heeft aangenomen van een kleinschalig ETL-proces, bestaande uit het inladen, decoderen, transformeren en opslaan van de dataset. |
4-12-26 al eerder bevinding gedaan dat tbv oversaicht wekren met notebooks het fijnst is

### Evaluatie
| ID | Datum | ID bevinding | Evaluatie |
|---|---|---|---|
| I1-EV1 | 29/11/2026 | I1-BEV1 | De huidige datatypes verhinderen een betrouwbare numerieke analyse. |
| I1-EV2 | 29/11/2026 | I1-BEV2 | Gecodeerde categorische waarden bemoeilijken de interpretatie van de dataset en de resultaten van de EDA. |
| I1-EV3 | 29/11/2026 | I1-BEV3 | Attributen met meerdere categorische waarden vereisen een passende encodingtechniek. |
| I1-EV4 | 01/12/2026 | I1-BEV4 | Het gebruik van ADR's en SDR's biedt mogelijk meerwaarde voor de onderbouwing van technische besluiten, maar brengt ook extra administratieve werkzaamheden met zich mee. |
| I1-EV5 | 01/12/2026 | I1-BEV5 | Door de datatypeconversie onder te brengen in een centrale functie kan dezelfde logica worden toegepast tijdens fase 2 en 3. Hiermee wordt dubbele code voorkomen en de consistentie gewaarborgd. |
| I1-EV6 | 01/12/2026 | I1-BEV6 | Datatypeconversie, label mapping en data encoding worden aangemerkt als blokkerend. Deze moeten tussentijds worden opgepakt om de huidige iteratie te kunnen vervolgen. |
| I1-EV7 | 04/12/2026 | I1-BEV7 | Multi-hot encoding maakt attributen met meerdere categorische waarden afzonderlijk analyseerbaar. |
| I1-EV8 | 04/12/2026 | I1-BEV8 | Door numerieke bandbreedtes op te splitsen in minimum- en maximumwaarden blijft de beschikbare informatie behouden. |
| I1-EV9 | 04/12/2026 | I1-BEV9 | Parquet biedt meerwaarde ten opzichte van CSV doordat de datatypes bij export en import behouden blijven. |
| I1-EV10 | 04/12/2026 | I1-BEV10, I1-BEV11 | Het relatief hoge aantal features ten opzichte van het aantal records vormt mogelijk een risico op overfitting. Daarnaast moeten de EDA-functies onderscheid maken tussen numerieke en binaire categorische variabelen om ongeschikte analyses te voorkomen. |
| I1-EV11 | 04/12/2026 | I1-BEV12 | De eerder vastgestelde noodzaak om datavoorbereiding naar voren te halen is in de praktijk bevestigd. Hiermee wordt de iteratieve aard van CRISP-DM zichtbaar: werkzaamheden uit fase 3 worden gedeeltelijk al binnen fase 2 uitgevoerd. |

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
| I1-BES9 | 04/12/2026 | I1-BEV7 | Multi-hot encoding wordt toegepast op attributen met meerdere categorische waarden. |
| I1-BES10 | 04/12/2026 | I1-BEV8 | Numerieke bandbreedtes worden opgesplitst in een minimum- en maximumkolom. |
| I1-BES11 | 04/12/2026 | I1-BEV9 | De verwerkte dataset wordt opgeslagen in Parquet-formaat. De oorspronkelijke CSV blijft ongewijzigd. |
| I1-BES12 | 04/12/2026 | I1-BEV11 | De EDA-functies worden aangepast zodat analyses worden geselecteerd op basis van het statistische datatype van de variabelen. |
| I1-BES13 | 04/12/2026 | I1-BEV12 | Het gerealiseerde ETL-proces wordt binnen fase 2 expliciet opgenomen als initiële preprocessing ten behoeve van EDA. De definitieve datavoorbereiding voor machine learning blijft onderdeel van fase 3. |

### Tussentijdse actiepunten
- [x] Gewenste datatypes per attribuut inventariseren.
- [x] Centrale datatypeconversiefunctie ontwikkelen en testen.
- [x] Datatypeconversie integreren in fase 2.
- [ ] Datatypeconversie integreren in fase 3.
- [x] Centrale label mapping-functie ontwikkelen en toepassen.
- [x] Geschikte data encoding selecteren en toepassen.
- [x] Numerieke bandbreedtes opsplitsen in minimum- en maximumwaarden.
- [x] Verwerkte dataset exporteren en importeren middels Parquet.
- [x] Initieel ETL-proces realiseren ten behoeve van EDA.
- [ ] Ontwerpdocument actualiseren op basis van bevindingen en besluiten.
- [ ] EDA-functies aanpassen aan de nieuwe datastructuur.
- [ ] EDA opnieuw uitvoeren na initiële preprocessing.
- [ ] Bevindingen uit de EDA evalueren en vastleggen.

### Actiepunten aan einde van iteratie
- [ ] Templates voor ADR's en SDR's opstellen.
- [ ] Referentiekolom toevoegen aan de besluitentabel.
- [ ] Relevante besluiten uitwerken in ADR's of SDR's.
- [ ] Meerwaarde en administratieve belasting evalueren.

### EDA-evaluatie

#### 2.2.3 Cardinality - I1-EDA1

##### Datum: 04/12/2026

##### Bevindingen
- Het attribuut `name` bevat 173 unieke waarden.
- Het attribuut `family` bevat 23 unieke waarden.
- Het attribuut `veil-type_universal` bevat slechts één unieke waarde.
- De overige encoded attributen bevatten twee unieke waarden.
- De numerieke attributen bevatten tussen de 12 en 21 unieke waarden.

##### Evaluatie
- De cardinaliteit van de encoded attributen komt overeen met de verwachte binaire representatie.
- Het attribuut `name` is vanwege de hoge cardinaliteit mogelijk ongeschikt als feature.
- Het attribuut `veil-type_universal` bevat geen variatie in de aanwezige waarden.

##### Vervolgacties
- [ ] Onderzoeken of `name` geschikt is als feature.
- [ ] Controleren op ontbrekende waarden bij `veil-type_universal`.
- [ ] Tijdens fase 3 bepalen of beide attributen verwijderd kunnen worden.


### Model-evaluatie
### Eindevaluatie
### Verbeterpunten volgende iteratie