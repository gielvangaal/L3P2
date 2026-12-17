# Iteraties – Mushroom classification

## I-01 – Exploratory Data Analysis (EDA)

### Voortgang – 17 december 2026

De algemene datasetanalyse en numerieke analyse zijn uitgevoerd en besproken. De categorische analyse is de volgende stap. Onderstaande bevindingen zijn gebaseerd op de eerder gerapporteerde resultaten; de analyses zijn niet opnieuw uitgevoerd tijdens deze bespreking.

### Dataset

- Bronbestand: `mushrooms_processed_I-01.parquet`.
- Volledige dataset: 173 records, 123 kolommen.
- Trainingsdataset: 121 records, waarvan 67 edible en 54 poisonous_or_not_recommended.
- Zes continue numerieke attributen: minimum en maximum van hoeddiameter, steelhoogte en steelbreedte.
- De meeste overige features zijn categorische kenmerken die binair zijn gecodeerd. Het opslagdatatype bepaalt niet automatisch de geschikte analysemethode.
- Geen duplicaten aangetroffen, ook zonder name. De gecontroleerde binaire waarden zijn geldig.

### Beschrijvende statistiek

Alle zes attributen hebben 121 geldige waarden. Bij alle attributen ligt het gemiddelde boven de mediaan.

| Attribuut | Mean | Std | Min | Q1 | Mediaan | Q3 | Max |
|---|---:|---:|---:|---:|---:|---:|---:|
| cap-diameter_min | 4.24 | 4.86 | 0.4 | 2 | 4 | 5 | 50 |
| cap-diameter_max | 9.73 | 7.16 | 1 | 5 | 8 | 12 | 50 |
| stem-height_min | 4.31 | 2.18 | 0 | 3 | 4 | 5 | 15 |
| stem-height_max | 9.02 | 4.57 | 0 | 6 | 8 | 10 | 35 |
| stem-width_min | 8.57 | 6.63 | 0 | 3 | 8 | 10 | 40 |
| stem-width_max | 16.17 | 14.36 | 0 | 7 | 12 | 20 | 100 |

Nulwaarden in vier attributen moeten nog op validiteit worden onderzocht.

### Variantie

- Variantie meet gekwadrateerde afwijkingen rond het gemiddelde, onafhankelijk van de volgorde van de records.
- Pandas var() gebruikt standaard steekproefvariantie (delen door n-1).
- De schaal en meeteenheid bepalen mede de grootte van de variantie. Voor binaire attributen ligt de populatievariantie tussen 0 en 0,25.
- Gekozen grenswaarde: 0,05 voor binaire features. Volgens de eerder gerapporteerde uitvoer vallen 30 attributen onder deze grens, waarvan vier met variantie nul. Controleer bij implementatie dat uitsluitend binaire features worden geselecteerd en dat de target is uitgesloten.
- Lage variantie is geen bewijs van irrelevantie: zeldzame kenmerken kunnen voorspellend zijn. De grenswaarde is een ontwerpkeuze die in een volgende iteratie kan worden geëvalueerd.

### Histogrammen en boxplots

Histogrammen tonen frequenties binnen numerieke intervallen; boxplots vatten de verdeling samen met kwartielen, mediaan en uitschieters. Meerdere verdelingen zijn rechtsscheef. Alle zes continue attributen vertonen uitschieters volgens de gerapporteerde boxplots. Opvallend zijn cap-diameter_min van 50 cm en stem-width_max van 100 mm. Statistische uitschieters zijn niet automatisch registratiefouten.

Een mediaan is de middelste gesorteerde waarde (bij een even aantal het gemiddelde van de twee middelste). Q1 en Q3 markeren ongeveer 25% en 75% van de verdeling; de box omvat de middelste 50%. Bij de gebruikelijke Tukey-boxplot liggen uitschieters buiten 1,5 maal de interkwartielafstand vanaf Q1 of Q3.

### Pearson-correlatie

Sterke positieve samenhang tussen afmetingen:

| Attributen | r |
|---|---:|
| stem-width_min / stem-width_max | 0.90 |
| stem-height_min / stem-height_max | 0.85 |
| cap-diameter_min / cap-diameter_max | 0.83 |
| cap-diameter_max / stem-width_max | 0.83 |
| cap-diameter_max / stem-width_min | 0.74 |

Correlatie met target (edible = 0, poisonous_or_not_recommended = 1):

| Attribuut | r |
|---|---:|
| stem-width_min | -0.19 |
| cap-diameter_max | -0.16 |
| cap-diameter_min | -0.14 |
| stem-width_max | -0.14 |
| stem-height_max | -0.10 |
| stem-height_min | -0.08 |

Alle zes vertonen een zwakke negatieve samenhang met de target. Grotere afmetingen komen gemiddeld iets vaker voor in de eetbare categorie, maar dit is geen betrouwbare individuele voorspelling. Zwakke Pearson-correlatie sluit niet-lineaire of gecombineerde voorspellende waarde niet uit.

### Besluitvorming

| ID | Aanleiding | Beslissing | Onderbouwing |
|---|---|---|---|
| I01-D01 | Ontbrekende waarden | Attributen met meer dan 40% ontbrekende waarden verwijderen. | Beperken van kunstmatig aangevulde waarden. |
| I01-D02 | Cardinaliteit | name uitsluiten als feature. | Unieke identificatie, geen generaliseerbaar kenmerk op zichzelf. |
| I01-D03 | Variantie | Binaire features met variantie lager dan 0,05 verwijderen. | Feature-reductie bij een kleine trainingsdataset. |

### Voorgestelde experimenten en openstaande controles

- Test het samenvoegen van minimum en maximum tot het midden van het bereik: (min + max) / 2, voor hoeddiameter, steelhoogte en steelbreedte. Hiermee worden zes continue features teruggebracht tot drie. Dit is geen gemeten gemiddelde; informatie over de breedte van het bereik gaat verloren. Vergelijk met een model met de oorspronkelijke zes features via validatie of cross-validatie; houd de testset apart. De sterke positieve correlaties motiveren het experiment maar bewijzen niet dat samenvoegen beter is.
- Onderzoek de geldigheid van nulwaarden en extreme afmetingen aan de hand van de oorspronkelijke bron. Voorstel: uitschieters behouden zolang geen fout is vastgesteld.
- Controleer overlap tussen features die wegens missing values en lage variantie worden verwijderd.
- Voer de categorische analyse uit: frequentieverdelingen, staafdiagrammen, kruistabellen, Cramér's V en Information Gain. Information Gain is ook toepasbaar op continue features met een passende methode.
- Leg definitieve keuzes vast in de centrale beslissingstabel en voer ze uit in Data Preparation.

### Leerinzichten

- EDA is het combineren van bevindingen om onderbouwde keuzes te maken; een individuele statistiek leidt niet automatisch tot een ingreep.
- Beschrijvende statistiek geeft een overzicht; histogrammen maken frequenties en scheefheid zichtbaar; boxplots maken spreiding en uitschieters zichtbaar; variantie meet spreiding; Pearson-correlatie meet lineaire samenhang.
- De oorspronkelijke preprocessing waarbij bereikwaarden in minimum en maximum zijn gesplitst, was nuttig om beide afzonderlijk te kunnen analyseren. Eventuele latere samenvoeging is een onderbouwde feature-engineeringstap binnen het iteratieve CRISP-DM-proces.
- Het doel is feature-reductie zonder relevante voorspellende informatie onnodig te verliezen.
