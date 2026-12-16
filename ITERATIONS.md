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

| ID | Bevinding | Evaluatie | Besluit |
|---|---|---|---|
| I1-EDA1-01 | `name` bevat 173 unieke waarden. | Functioneert feitelijk als identifier. | Verwijderen uit beide datasets. |
| I1-EDA1-02 | `family` bevat 23 unieke waarden. | Taxonomische informatie kan relevant zijn voor classificatie. | Encoden indien deze informatie beschikbaar is bij toekomstige voorspellingen. Anders uitsluiten. |
| I1-EDA1-03 | `veil-type_universal` bevat één unieke niet-ontbrekende waarde. | Geen variatie binnen de beschikbare waarden. | Verwijderen uit beide datasets. |
| I1-EDA1-04 | Overige encoded features bevatten twee unieke waarden. | Komt overeen met de verwachte binaire representatie. | Behouden. |
| I1-EDA1-05 | Numerieke features bevatten tussen de 12 en 21 unieke waarden. | Voldoende variatie aanwezig. | Behouden. |

#### 2.2.4 Descriptive Statistics – I1-EDA2

Datum: 06/12/2026

| ID | Bevinding | Evaluatie | Besluit |
|---|---|---|---|
| I1-EDA2-01 | Alle numerieke features bevatten 173 waarden. | Geen ontbrekende waarden. | Geen numerieke imputatie toepassen op de oorspronkelijke features. |
| I1-EDA2-02 | Gemiddelden liggen boven de medianen. | Mogelijk rechtsscheve verdelingen. | Geen verdelingstransformaties toepassen. |
| I1-EDA2-03 | Relatief hoge maximumwaarden aanwezig. | Mogelijke outliers, maar niet aantoonbaar onjuist. | Behouden in beide datasets. |
| I1-EDA2-04 | Nulwaarden aanwezig bij steelafmetingen. | Kunnen duiden op het ontbreken van een steel. | Behouden. Rekening houden met deling door nul bij feature engineering. |

#### 2.2.5 Variance – I1-EDA3

Datum: 06/12/2026

| ID | Bevinding | Evaluatie | Besluit |
|---|---|---|---|
| I1-EDA3-01 | `veil-type_universal` heeft een variantie van 0 en bevat 94,8% ontbrekende waarden. | Nauwelijks bruikbare informatie. | Verwijderen uit beide datasets. |
| I1-EDA3-02 | `habitat_waste`, `stem-color_buff`, `habitat_urban` en `ring-type_movable` komen slechts één keer voor in de volledige dataset. | Zeldzame kenmerken, maar mogelijk relevant voor classificatie. | Behouden in de complete dataset indien variatie aanwezig is in de trainingsdata. |
| I1-EDA3-03 | Numerieke features verschillen sterk in variantie en schaal. | Schaalverschillen kunnen bepaalde algoritmen beïnvloeden. | StandardScaler toepassen op kwantitatieve features bij schaalgevoelige algoritmen. |

#### 2.3.1 Class Distribution – I1-EDA4

Datum: 06/12/2026

| ID | Bevinding | Evaluatie | Besluit |
|---|---|---|---|
| I1-EDA4-01 | De trainingsdata bevat 77 giftige of niet-aanbevolen en 61 eetbare paddenstoelen. | Geen sterke class imbalance. | Geen class balancing toepassen. De oorspronkelijke klasseverhouding bij synthetische datageneratie zoveel mogelijk behouden. |

#### 2.3.2.1 Histograms – I1-EDA5

Datum: 06/12/2026

| ID | Bevinding | Evaluatie | Besluit |
|---|---|---|---|
| I1-EDA5-01 | Numerieke features vertonen rechtsscheve verdelingen. | Kleine afmetingen komen vaker voor dan grote afmetingen. | Geen aanvullende verdelingstransformaties toepassen. |
| I1-EDA5-02 | Enkele opvallend hoge waarden zijn zichtbaar. | Mogelijke outliers, maar niet aantoonbaar onjuist. | Behouden in beide datasets. |

#### 2.3.2.2 Pearson Correlation Matrix – I1-EDA6

Datum: 11/12/2026

| ID | Bevinding | Evaluatie | Besluit |
|---|---|---|---|
| I1-EDA6-01 | Minimum- en maximumafmetingen vertonen sterke correlaties (0,83–0,90). | Features bevatten mogelijk overlappende informatie. | Minimum- en maximumwaarden behouden in de complete dataset. In de reduced dataset vervangen door gemiddelde afmetingen en bandbreedtes. |
| I1-EDA6-02 | Maximale hoeddiameter en maximale steeldikte hebben een correlatie van 0,83. | Absolute afmetingen vertonen sterke onderlinge samenhang. | Verhoudingsfeatures ontwikkelen voor de reduced dataset. |
| I1-EDA6-03 | Correlaties tussen de numerieke features en de target liggen tussen -0,07 en -0,18. | Afzonderlijke afmetingen vertonen weinig lineaire samenhang met de target. | Afgeleide numerieke features ontwikkelen en meenemen in featureselectie. |

#### 2.3.2.3 Boxplots and Outliers – I1-EDA7

Datum: 11/12/2026

| ID | Bevinding | Evaluatie | Besluit |
|---|---|---|---|
| I1-EDA7-01 | Numerieke features bevatten uitschieters. | Geen bewijs dat deze waarden onjuist zijn. | Geen outlier removal of capping toepassen. |

#### 2.3.3.1–3 Frequency Distribution, Bar Charts and Crosstabs – I1-EDA8

Datum: 11/12/2026

| ID | Bevinding | Evaluatie | Besluit |
|---|---|---|---|
| I1-EDA8-01 | Bruine hoeden, bosrijke habitats en de herfst zijn sterk vertegenwoordigd. | Niet alle categorieën zijn even sterk vertegenwoordigd. | Ongelijke vertegenwoordiging vastleggen als onderzoeksbeperking. |
| I1-EDA8-02 | Sommige features bevatten geen variatie binnen de trainingsdata. | Het model kan voor deze features geen verband leren. | Constante features verwijderen uit beide datasets. |
| I1-EDA8-03 | Categorische kenmerken komen regelmatig voor binnen beide targetklassen. | Afzonderlijke categorieën zijn niet altijd onderscheidend. | Categorische features behouden in de complete dataset en automatisch selecteren voor de reduced dataset. |
| I1-EDA8-04 | Een record kan meerdere habitats en seizoenen bevatten. | Het aantal habitats en seizoenen kan als aanvullende informatie worden gebruikt. | `habitat_count` en `season_count` ontwikkelen voor de reduced dataset. |

#### 2.3.3.4 Cramér's V – I1-EDA9

Datum: 11/12/2026

| ID | Bevinding | Evaluatie | Besluit |
|---|---|---|---|
| I1-EDA9-01 | `stem-root_bulbous` (0,46), `stem-root_rooted` (0,44) en `veil-color_yellow` (0,38) vertonen de sterkste samenhang met de target. | Deze features bevatten mogelijk relevante informatie voor classificatie. | Behouden in de complete dataset. |
| I1-EDA9-02 | De hoogst scorende features bevatten veel ontbrekende waarden. | De scores zijn gebaseerd op relatief weinig waarnemingen. | Deze features niet rechtstreeks selecteren op basis van Cramér's V. |
| I1-EDA9-03 | Geen afzonderlijke onderzochte categorische feature heeft een Cramér's V boven 0,50. | Er is geen afzonderlijke categorische feature met een zeer sterke samenhang. | Combinaties van features laten beoordelen door de classificatiemodellen. |

#### 2.3.3.5 Information Gain / Mutual Information – I1-EDA10

Datum: 11/12/2026

| ID | Bevinding | Evaluatie | Besluit |
|---|---|---|---|
| I1-EDA10-01 | Mutual Information loopt stuk op ontbrekende waarden. Bij complete-case deletion blijven geen records over. | De dataset moet eerst worden voorbereid. | Mutual Information niet toepassen binnen EDA. |
| I1-EDA10-02 | Er is behoefte aan aanzienlijke dimensionaliteitsreductie. | Mutual Information biedt een methode om features te rangschikken op informatiewaarde ten opzichte van de target. | SelectKBest met Mutual Information toepassen tijdens Data Preparation met k=5. |

#### 2.4.1 Missing Values – I1-EDA11

Datum: 11/12/2026

| ID | Bevinding | Evaluatie | Besluit |
|---|---|---|---|
| I1-EDA11-01 | `veil-type`, `spore-print-color`, `veil-color` en `stem-root` bevatten meer dan 85% ontbrekende waarden. | Beperkte hoeveelheid beschikbare informatie. | Behouden in de complete dataset, met uitzondering van `veil-type_universal`. Verwijderen uit de reduced dataset. |
| I1-EDA11-02 | `stem-surface` bevat circa 62% ontbrekende waarden. | Voor minder dan de helft van de records is informatie beschikbaar. | Behouden in de complete dataset. Verwijderen uit de reduced dataset. |
| I1-EDA11-03 | `gill-spacing`, `cap-surface`, `gill-attachment` en `ring-type` bevatten eveneens ontbrekende waarden. | Verwijdering van deze features leidt mogelijk tot onnodig informatieverlies. | Behouden en ontbrekende waarden expliciet representeren. |
| I1-EDA11-04 | Ontbrekende waarden kunnen zowel onbekende als afwezige kenmerken representeren. | Een ontbrekende waarde mag niet zonder meer gelijkgesteld worden aan 0. | Bestaande `none`-categorieën behouden. Ontbrekende waarden representeren middels afzonderlijke `unknown`-features. |
| I1-EDA11-05 | Geen enkel trainingsrecord is volledig gevuld. | Complete-case deletion leidt tot verlies van alle trainingsrecords. | Geen records verwijderen vanwege ontbrekende featurewaarden. |

#### 2.4.2 Duplicate Records – I1-EDA12

Datum: 11/12/2026

| ID | Bevinding | Evaluatie | Besluit |
|---|---|---|---|
| I1-EDA12-01 | Geen dubbele records aangetroffen, zowel met als zonder `name`. | Geen redundantie in de vorm van identieke records. | Geen deduplicatie toepassen. |

#### Overkoepelende EDA-evaluatie – I1-EDA13

Datum: 11/12/2026

| ID | Bevinding | Evaluatie | Besluit |
|---|---|---|---|
| I1-EDA13-01 | Het aantal features is relatief hoog ten opzichte van de 138 trainingsrecords. | Verhoogd risico op overfitting. | Een complete en een reduced dataset ontwikkelen en vergelijken. |
| I1-EDA13-02 | Numerieke features vertonen onderlinge samenhang en categorische features zijn uitgebreid door multi-hot encoding. | Er zijn mogelijkheden voor dimensionaliteitsreductie. | Feature elimination, feature engineering en feature selection combineren voor de reduced dataset. |
| I1-EDA13-03 | Er is een beperkte hoeveelheid trainingsdata beschikbaar. | Synthetische data kan mogelijk bijdragen aan modelprestaties en generaliseerbaarheid. | Voor beide datasets een synthetisch aangevulde variant genereren. |
| I1-EDA13-04 | Een beperkte hoeveelheid oorspronkelijke records is beschikbaar voor evaluatie. | Een enkele train-test-splitsing geeft beperkt inzicht in de stabiliteit van modelprestaties. | Stratified 5-fold cross-validation toepassen. |

---

### Actiepunten Data Preparation

#### Datasetstrategie

Per iteratie worden vier datasetvarianten gegenereerd.

| ID | Dataset | Feature reduction | Synthetic augmentation |
|---|---|---|---|
| DS01 | Complete | Nee | Nee |
| DS02 | Reduced | Ja | Nee |
| DS03 | Complete synthetic | Nee | Ja |
| DS04 | Reduced synthetic | Ja | Ja |

De complete dataset bevat alle bruikbare oorspronkelijke features.

De reduced dataset bevat vijf features die zijn geselecteerd na
feature elimination en feature engineering.

DS03 en DS04 bevatten zowel oorspronkelijke als synthetische records.

Referenties: I1-EDA13-01, I1-EDA13-02, I1-EDA13-03.

#### 3.1 Gemeenschappelijke preprocessing

Van toepassing op DS01, DS02, DS03 en DS04.

##### Feature elimination

- [ ] `name` verwijderen. (I1-EDA1-01)
- [ ] `veil-type_universal` verwijderen. (I1-EDA1-03, I1-EDA3-01)
- [ ] Constante features verwijderen middels VarianceThreshold
      met threshold=0. (I1-EDA8-02)

##### Encoding

- [ ] `family` encoden indien beschikbaar bij toekomstige
      voorspellingen. Anders uitsluiten. (I1-EDA1-02)
- [ ] Target encoden:
      - `edible` = 0
      - `poisonous_or_not_recommended` = 1

##### Missing value handling

- [ ] De volgende features aanmaken: (I1-EDA11-03, I1-EDA11-04)
      - `cap-surface_unknown`
      - `gill-attachment_unknown`
      - `gill-spacing_unknown`
      - `stem-root_unknown`
      - `stem-surface_unknown`
      - `veil-color_unknown`
      - `ring-type_unknown`
      - `spore-print-color_unknown`
- [ ] Unknown-features opbouwen op basis van de oorspronkelijke
      ontbrekende waarden, voordat deze worden vervangen door 0.
- [ ] Unknown-indicatoren toevoegen voor eventuele overige features
      waarin ontbrekende waarden aanwezig zijn.
- [ ] Resterende ontbrekende binaire waarden vervangen door 0.
- [ ] Bestaande `none`-categorieën behouden.
- [ ] Geen records verwijderen. (I1-EDA11-05)
- [ ] Geen numerieke imputatie toepassen op de oorspronkelijke
      numerieke features. (I1-EDA2-01)

##### Overige preprocessing

- [ ] Alle uitschieters behouden. (I1-EDA2-03, I1-EDA7-01)
- [ ] Nulwaarden behouden. (I1-EDA2-04)
- [ ] Geen verdelingstransformaties toepassen. (I1-EDA5-01)
- [ ] Geen deduplicatie toepassen. (I1-EDA12-01)
- [ ] Geen class balancing toepassen. (I1-EDA4-01)

#### 3.2 Complete dataset (DS01)

- [ ] Alle features behouden die na de gemeenschappelijke
      preprocessing overblijven. (I1-EDA13-01)
- [ ] `cap-diameter_min` behouden. (I1-EDA6-01)
- [ ] `cap-diameter_max` behouden. (I1-EDA6-01)
- [ ] `stem-height_min` behouden. (I1-EDA6-01)
- [ ] `stem-height_max` behouden. (I1-EDA6-01)
- [ ] `stem-width_min` behouden. (I1-EDA6-01)
- [ ] `stem-width_max` behouden. (I1-EDA6-01)
- [ ] Dataset opslaan als Parquet.
- [ ] Aantal records en features vastleggen.

#### 3.3 Reduced dataset (DS02)

DS02 wordt afgeleid van DS01.

##### 3.3.1 Feature elimination

Features met meer dan 50% ontbrekende waarden worden verwijderd
uit de reduced dataset.

Referenties: I1-EDA9-02, I1-EDA11-01, I1-EDA11-02.

- [ ] `spore-print-color_black` verwijderen.
- [ ] `spore-print-color_brown` verwijderen.
- [ ] `spore-print-color_gray` verwijderen.
- [ ] `spore-print-color_green` verwijderen.
- [ ] `spore-print-color_pink` verwijderen.
- [ ] `spore-print-color_purple` verwijderen.
- [ ] `spore-print-color_white` verwijderen.
- [ ] `spore-print-color_unknown` verwijderen.
- [ ] `veil-color_black` verwijderen.
- [ ] `veil-color_brown` verwijderen.
- [ ] `veil-color_purple` verwijderen.
- [ ] `veil-color_red` verwijderen.
- [ ] `veil-color_white` verwijderen.
- [ ] `veil-color_yellow` verwijderen.
- [ ] `veil-color_unknown` verwijderen.
- [ ] `stem-root_bulbous` verwijderen.
- [ ] `stem-root_club` verwijderen.
- [ ] `stem-root_f` verwijderen.
- [ ] `stem-root_rooted` verwijderen.
- [ ] `stem-root_swollen` verwijderen.
- [ ] `stem-root_unknown` verwijderen.
- [ ] `stem-surface_fibrous` verwijderen.
- [ ] `stem-surface_grooves` verwijderen.
- [ ] `stem-surface_none` verwijderen.
- [ ] `stem-surface_scaly` verwijderen.
- [ ] `stem-surface_shiny` verwijderen.
- [ ] `stem-surface_silky` verwijderen.
- [ ] `stem-surface_smooth` verwijderen.
- [ ] `stem-surface_sticky` verwijderen.
- [ ] `stem-surface_unknown` verwijderen.

De grens van 50% is een experimentele ontwerpkeuze voor ITER-001.

##### 3.3.2 Feature engineering

| Nieuwe feature | Berekening | Referentie |
|---|---|---|
| `cap-diameter_avg` | (min + max) / 2 | I1-EDA6-01 |
| `stem-height_avg` | (min + max) / 2 | I1-EDA6-01 |
| `stem-width_avg` | (min + max) / 2 | I1-EDA6-01 |
| `cap-diameter_range` | max - min | I1-EDA6-01 |
| `stem-height_range` | max - min | I1-EDA6-01 |
| `stem-width_range` | max - min | I1-EDA6-01 |
| `cap_stem_ratio` | Gemiddelde hoeddiameter / gemiddelde steelhoogte | I1-EDA6-02, I1-EDA6-03 |
| `stem_slenderness` | Gemiddelde steelhoogte / gemiddelde steelbreedte | I1-EDA6-02, I1-EDA6-03 |
| `season_count` | Aantal aanwezige seizoenen | I1-EDA8-04 |
| `habitat_count` | Aantal aanwezige habitats | I1-EDA8-04 |

- [ ] `cap-diameter_avg` aanmaken.
- [ ] `stem-height_avg` aanmaken.
- [ ] `stem-width_avg` aanmaken.
- [ ] `cap-diameter_range` aanmaken.
- [ ] `stem-height_range` aanmaken.
- [ ] `stem-width_range` aanmaken.
- [ ] `cap_stem_ratio` aanmaken.
- [ ] `stem_slenderness` aanmaken.
- [ ] `season_count` aanmaken.
- [ ] `habitat_count` aanmaken.
- [ ] Meeteenheden gelijkstellen bij verhoudingsberekeningen.
- [ ] Deling door nul afhandelen middels waarde 0 en een
      afzonderlijke indicator voor de ongedefinieerde verhouding.
      (I1-EDA2-04)
- [ ] Unknown-features uitsluiten bij het berekenen van
      `season_count` en `habitat_count`.

Na het genereren van de nieuwe features:

- [ ] `cap-diameter_min` verwijderen.
- [ ] `cap-diameter_max` verwijderen.
- [ ] `stem-height_min` verwijderen.
- [ ] `stem-height_max` verwijderen.
- [ ] `stem-width_min` verwijderen.
- [ ] `stem-width_max` verwijderen.

##### 3.3.3 Feature selection

Referenties: I1-EDA9-02, I1-EDA10-02, I1-EDA13-01.

- [ ] Constante features verwijderen middels VarianceThreshold.
- [ ] Mutual Information berekenen voor alle resterende features.
- [ ] Binaire features en aantallen als discrete features behandelen.
- [ ] Kwantitatieve afmetingen en verhoudingen als continue
      features behandelen.
- [ ] SelectKBest toepassen met k=5.
- [ ] De vijf geselecteerde features vastleggen.
- [ ] Alle overige features verwijderen.
- [ ] Target behouden.

##### 3.3.4 Export

- [ ] Dataset opslaan als Parquet.
- [ ] Aantal records vastleggen.
- [ ] Controleren of de dataset exact vijf features en één
      target bevat.

#### 3.4 Synthetic data generation (DS03 en DS04)

Referenties: I1-EDA4-01, I1-EDA13-03.

Synthetische data wordt gegenereerd nadat de oorspronkelijke
datasetvarianten zijn voorbereid en voordat modeltraining
plaatsvindt.

DS03 wordt gegenereerd vanuit DS01. DS04 wordt vervolgens
afgeleid van DS03 met dezelfde transformaties en geselecteerde
features als DS02.

##### 3.4.1 Synthetic data generation

- [ ] Gaussian Copula als synthesemethode implementeren.
- [ ] De synthesizer uitsluitend fitten op oorspronkelijke
      trainingsrecords.
- [ ] Evenveel synthetische als oorspronkelijke trainingsrecords
      genereren (verhouding 1:1).
- [ ] De oorspronkelijke targetverhouding zoveel mogelijk behouden.
- [ ] Random state vastleggen.

##### 3.4.2 Synthetic data validation

- [ ] Controleren of binaire features uitsluitend 0 en 1 bevatten.
- [ ] Controleren of de target uitsluitend 0 en 1 bevat.
- [ ] Controleren of numerieke afmetingen niet negatief zijn.
- [ ] Controleren of minimumwaarden kleiner dan of gelijk zijn
      aan maximumwaarden.
- [ ] Controleren op ontbrekende waarden.
- [ ] Controleren op exacte kopieën van oorspronkelijke records.
- [ ] Controleren op tegenstrijdigheden tussen unknown-features
      en aanwezige categorieën.
- [ ] Ongeldige synthetische records afwijzen en vervangen.
- [ ] Class distribution vergelijken.
- [ ] Numerieke verdelingen vergelijken middels histogrammen.
- [ ] Categorische verdelingen vergelijken middels bar charts.
- [ ] Onderlinge numerieke correlaties vergelijken middels Pearson.

##### 3.4.3 Complete synthetic dataset (DS03)

- [ ] Gevalideerde synthetische records toevoegen aan DS01.
- [ ] Dezelfde features behouden als DS01.
- [ ] Dataset opslaan als Parquet.
- [ ] Aantal oorspronkelijke records vastleggen.
- [ ] Aantal synthetische records vastleggen.

##### 3.4.4 Reduced synthetic dataset (DS04)

- [ ] DS03 als uitgangspunt gebruiken.
- [ ] Feature elimination uit stap 3.3.1 toepassen.
- [ ] Feature engineering uit stap 3.3.2 toepassen.
- [ ] Dezelfde vijf geselecteerde features als DS02 behouden.
- [ ] Geen nieuwe featureselectie uitvoeren op synthetische data.
- [ ] Dataset opslaan als Parquet.
- [ ] Aantal oorspronkelijke records vastleggen.
- [ ] Aantal synthetische records vastleggen.

#### 3.5 Datasetvalidatie

- [ ] Controleren of alle vier de datasetvarianten beschikbaar zijn.
- [ ] Controleren of DS01 en DS03 dezelfde features bevatten.
- [ ] Controleren of DS02 en DS04 dezelfde vijf features bevatten.
- [ ] Controleren of alle datasets dezelfde target hanteren.
- [ ] Controleren op ontbrekende waarden.
- [ ] Controleren op ongeldige waarden.
- [ ] Controleren op data leakage.
- [ ] Controleren of validatie- en testdata geen synthetische
      records bevatten.

#### 3.6 Datasetoverzicht

| Kenmerk | DS01 | DS02 | DS03 | DS04 |
|---|---|---|---|---|
| Oorspronkelijke trainingsrecords | 138 | 138 | 138 | 138 |
| Synthetische trainingsrecords | 0 | 0 | 138 | 138 |
| Totaal trainingsrecords | 138 | 138 | 276 | 276 |
| Aantal features | | 5 | | 5 |
| Aantal targetklassen | 2 | 2 | 2 | 2 |
| Ontbrekende waarden | 0 | 0 | 0 | 0 |

Bovenstaande aantallen zijn de beoogde aantallen voor de
uiteindelijke training op de volledige trainingsset.

---

### Actiepunten Modeling

#### 4.1 Test design

Referenties: I1-EDA13-01, I1-EDA13-04.

- [ ] Dezelfde oorspronkelijke train-test-splitsing hanteren
      voor alle datasetvarianten en iteraties.
- [ ] Dezelfde stratified 5-fold cross-validation-splitsingen
      hanteren voor alle experimenten binnen de iteratie.
- [ ] Preprocessing uitsluitend fitten binnen de trainingsfolds.
- [ ] Featureselectie uitsluitend fitten binnen de trainingsfolds.
- [ ] Synthetische data uitsluitend genereren binnen de
      trainingsfolds.
- [ ] Validatiedata uitsluitend uit oorspronkelijke records
      laten bestaan.
- [ ] Testdata uitsluitend uit oorspronkelijke records laten bestaan.
- [ ] Testdata niet gebruiken voor modelselectie.

#### 4.2 Feature scaling

Referentie: I1-EDA3-03.

- [ ] StandardScaler toepassen op kwantitatieve features bij
      schaalgevoelige algoritmen.
- [ ] Binaire features niet schalen.
- [ ] Scaler uitsluitend fitten op de trainingsfolds.

#### 4.3 Modelselectie

- [ ] DummyClassifier implementeren als referentiemodel.
- [ ] Logistic Regression implementeren.
- [ ] K-Nearest Neighbors implementeren.
- [ ] Decision Tree implementeren.
- [ ] Random Forest implementeren.
- [ ] Baseline-hyperparameters vastleggen.
- [ ] Random states vastleggen.

#### 4.4 Model training

| Model | DS01 | DS02 | DS03 | DS04 |
|---|---|---|---|---|
| DummyClassifier | Pending | Pending | Pending | Pending |
| Logistic Regression | Pending | Pending | Pending | Pending |
| K-Nearest Neighbors | Pending | Pending | Pending | Pending |
| Decision Tree | Pending | Pending | Pending | Pending |
| Random Forest | Pending | Pending | Pending | Pending |

- [ ] Alle modellen trainen op DS01.
- [ ] Alle modellen trainen op DS02.
- [ ] Alle modellen trainen op DS03.
- [ ] Alle modellen trainen op DS04.
- [ ] Dezelfde baseline-hyperparameters per model hanteren
      over de vier datasetvarianten.
- [ ] Modelprestaties vastleggen.
- [ ] Trainingstijden vastleggen.
- [ ] Geselecteerde features per trainingsfold vastleggen.

---

### Actiepunten Evaluation

#### 5.1 Evaluatiemetrieken

Recall voor de giftige of niet-aanbevolen klasse wordt
gehanteerd als primaire evaluatiemetriek.

- [ ] Accuracy berekenen.
- [ ] Precision berekenen.
- [ ] Recall berekenen.
- [ ] F1-score berekenen.
- [ ] Confusion matrices genereren.
- [ ] False negatives afzonderlijk beoordelen.
- [ ] Gemiddelde cross-validation scores vastleggen.
- [ ] Standaarddeviatie van cross-validation scores vastleggen.

#### 5.2 Datasetvergelijking

| Vergelijking | Onderzoeksvraag | Referentie |
|---|---|---|
| DS01 vs DS02 | Wat is de invloed van feature reduction? | I1-EDA13-01, I1-EDA13-02 |
| DS01 vs DS03 | Wat is de invloed van synthetische data op de complete dataset? | I1-EDA13-03 |
| DS02 vs DS04 | Wat is de invloed van synthetische data op de reduced dataset? | I1-EDA13-03 |
| DS03 vs DS04 | Wat is de invloed van feature reduction bij synthetisch aangevulde trainingsdata? | I1-EDA13-02, I1-EDA13-03 |
| DS01 vs DS04 | Wat is de gecombineerde invloed van feature reduction en synthetische data? | I1-EDA13-01, I1-EDA13-03 |

- [ ] Invloed van feature reduction vaststellen.
- [ ] Invloed van synthetische data vaststellen.
- [ ] Gecombineerde invloed vaststellen.
- [ ] Stabiliteit van de modelprestaties vergelijken.
- [ ] Trainingstijden vergelijken.

#### 5.3 Resultaten

| Model | Dataset | Accuracy | Precision | Recall | F1 | CV std |
|---|---|---|---|---|---|---|
| | | | | | | |

#### 5.4 Evaluatie besluiten

| Referentie | Besluit | Resultaat | Evaluatie | Vervolg |
|---|---|---|---|---|
| I1-EDA6-01 | Minimum- en maximumwaarden vervangen door gemiddelden en bandbreedtes in DS02 en DS04. | | | |
| I1-EDA6-02 | Verhoudingsfeatures ontwikkelen. | | | |
| I1-EDA8-04 | Habitat- en seizoensaantallen toevoegen. | | | |
| I1-EDA10-02 | SelectKBest met k=5 toepassen. | | | |
| I1-EDA11-01 | Features met veel ontbrekende waarden verwijderen uit de reduced datasets. | | | |
| I1-EDA13-01 | Complete en reduced datasets vergelijken. | | | |
| I1-EDA13-03 | Synthetische data toevoegen. | | | |

#### 5.5 Eindevaluatie

- [ ] Best presterende model vaststellen op basis van cross-validation.
- [ ] Best presterende datasetvariant vaststellen.
- [ ] Geselecteerd model opnieuw trainen op de volledige
      trainingsset.
- [ ] Geselecteerd model evalueren op de oorspronkelijke testset.
- [ ] Baseline vastleggen.
- [ ] Onderzoeksbeperkingen vastleggen.
- [ ] EDA-besluiten evalueren op basis van modelprestaties.
- [ ] Verbeterpunten voor de volgende iteratie formuleren.

### Model-evaluatie

### Eindevaluatie

### Verbeterpunten volgende iteratie